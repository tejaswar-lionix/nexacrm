"""Pipeline repository."""
from typing import List, Optional
from uuid import UUID
from sqlalchemy import select, and_
from sqlalchemy.ext.asyncio import AsyncSession
from app.pipelines.models import Pipeline, PipelineStage


class PipelineRepository:
    async def get_by_id(self, db: AsyncSession, pipeline_id: UUID, org_id: UUID) -> Optional[Pipeline]:
        result = await db.execute(select(Pipeline).where(and_(Pipeline.id == pipeline_id, Pipeline.organization_id == org_id, Pipeline.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID) -> List[Pipeline]:
        result = await db.execute(select(Pipeline).where(and_(Pipeline.organization_id == org_id, Pipeline.is_deleted == False)).order_by(Pipeline.name))
        return list(result.scalars().all())

    async def create(self, db: AsyncSession, pipeline: Pipeline) -> Pipeline:
        db.add(pipeline); await db.flush(); await db.refresh(pipeline); return pipeline

    async def update(self, db: AsyncSession, pipeline: Pipeline, data: dict) -> Pipeline:
        for k, v in data.items():
            if v is not None and hasattr(pipeline, k): setattr(pipeline, k, v)
        await db.flush(); await db.refresh(pipeline); return pipeline

    async def get_stages(self, db: AsyncSession, pipeline_id: UUID, org_id: UUID) -> List[PipelineStage]:
        result = await db.execute(select(PipelineStage).where(
            and_(PipelineStage.pipeline_id == pipeline_id, PipelineStage.organization_id == org_id, PipelineStage.is_active == True)
        ).order_by(PipelineStage.order))
        return list(result.scalars().all())

    async def create_stage(self, db: AsyncSession, stage: PipelineStage) -> PipelineStage:
        db.add(stage); await db.flush(); await db.refresh(stage); return stage


pipeline_repository = PipelineRepository()
