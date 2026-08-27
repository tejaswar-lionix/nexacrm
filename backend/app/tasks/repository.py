"""Task repository."""
from typing import List, Optional, Tuple
from uuid import UUID
from datetime import datetime, timezone
from sqlalchemy import func, select, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from app.tasks.models import Task


class TaskRepository:
    async def get_by_id(self, db: AsyncSession, task_id: UUID, org_id: UUID) -> Optional[Task]:
        result = await db.execute(select(Task).where(and_(Task.id == task_id, Task.organization_id == org_id, Task.is_deleted == False)))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, org_id: UUID, *, skip: int = 0, limit: int = 20,
                        search: Optional[str] = None, status: Optional[str] = None, priority: Optional[str] = None,
                        assignee_id: Optional[UUID] = None, deal_id: Optional[UUID] = None) -> Tuple[List[Task], int]:
        base = and_(Task.organization_id == org_id, Task.is_deleted == False)
        query = select(Task).where(base)
        count_q = select(func.count()).select_from(Task).where(base)
        if search: query = query.where(Task.title.ilike(f"%{search}%")); count_q = count_q.where(Task.title.ilike(f"%{search}%"))
        if status: query = query.where(Task.status == status); count_q = count_q.where(Task.status == status)
        if priority: query = query.where(Task.priority == priority); count_q = count_q.where(Task.priority == priority)
        if assignee_id: query = query.where(Task.assignee_id == assignee_id); count_q = count_q.where(Task.assignee_id == assignee_id)
        if deal_id: query = query.where(Task.deal_id == deal_id); count_q = count_q.where(Task.deal_id == deal_id)
        total = (await db.execute(count_q)).scalar() or 0
        result = await db.execute(query.order_by(Task.due_date.asc().nullslast(), Task.created_at.desc()).offset(skip).limit(limit))
        return list(result.scalars().all()), total

    async def create(self, db: AsyncSession, task: Task) -> Task:
        db.add(task); await db.flush(); await db.refresh(task); return task

    async def update(self, db: AsyncSession, task: Task, data: dict) -> Task:
        for k, v in data.items():
            if v is not None and hasattr(task, k): setattr(task, k, v)
        task.updated_at = datetime.now(timezone.utc)
        await db.flush(); await db.refresh(task); return task


task_repository = TaskRepository()
