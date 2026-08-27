"""Pipeline service layer."""
from typing import List, Optional
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError
from app.core.logging import get_logger
from app.pipelines.models import Pipeline, PipelineStage
from app.pipelines.repository import pipeline_repository
from app.pipelines.schemas import PipelineCreate, PipelineUpdate, PipelineStageCreate

logger = get_logger("pipelines")

DEFAULT_STAGES = [
    {"name": "New Lead", "key": "new_lead", "order": 1, "probability": 10, "color": "#6366f1"},
    {"name": "Qualified", "key": "qualified", "order": 2, "probability": 25, "color": "#8b5cf6"},
    {"name": "Discovery", "key": "discovery", "order": 3, "probability": 40, "color": "#a855f7"},
    {"name": "Proposal", "key": "proposal", "order": 4, "probability": 60, "color": "#d946ef"},
    {"name": "Negotiation", "key": "negotiation", "order": 5, "probability": 80, "color": "#f59e0b"},
    {"name": "Closed Won", "key": "closed_won", "order": 6, "probability": 100, "color": "#22c55e", "is_won": True},
    {"name": "Closed Lost", "key": "closed_lost", "order": 7, "probability": 0, "color": "#ef4444", "is_lost": True},
]


class PipelineService:
    async def create_pipeline(self, db: AsyncSession, org_id: UUID, data: PipelineCreate, user_id: UUID) -> Pipeline:
        pipeline = Pipeline(id=uuid4(), organization_id=org_id, name=data.name, description=data.description,
                           is_default=data.is_default, created_by=user_id)
        pipeline = await pipeline_repository.create(db, pipeline)
        stages = data.stages or [PipelineStageCreate(**s) for s in DEFAULT_STAGES]
        for s in stages:
            stage = PipelineStage(id=uuid4(), organization_id=org_id, pipeline_id=pipeline.id,
                                  name=s.name, key=s.key, order=s.order, probability=s.probability,
                                  expected_duration_days=s.expected_duration_days, required_fields=s.required_fields,
                                  validation_rules=s.validation_rules, automation_triggers=s.automation_triggers,
                                  color=s.color, is_won=s.is_won, is_lost=s.is_lost, created_by=user_id)
            await pipeline_repository.create_stage(db, stage)
        return pipeline

    async def get_pipeline(self, db: AsyncSession, pipeline_id: UUID, org_id: UUID) -> Pipeline:
        pipeline = await pipeline_repository.get_by_id(db, pipeline_id, org_id)
        if not pipeline: raise NotFoundError("Pipeline", pipeline_id)
        return pipeline

    async def list_pipelines(self, db: AsyncSession, org_id: UUID) -> List[Pipeline]:
        return await pipeline_repository.get_multi(db, org_id)

    async def get_stages(self, db: AsyncSession, pipeline_id: UUID, org_id: UUID) -> List[PipelineStage]:
        await self.get_pipeline(db, pipeline_id, org_id)
        return await pipeline_repository.get_stages(db, pipeline_id, org_id)

    async def update_pipeline(self, db: AsyncSession, pipeline_id: UUID, org_id: UUID, data: PipelineUpdate) -> Pipeline:
        pipeline = await self.get_pipeline(db, pipeline_id, org_id)
        return await pipeline_repository.update(db, pipeline, data.model_dump(exclude_unset=True))


pipeline_service = PipelineService()
