"""Task service layer."""
from datetime import datetime, timezone
from typing import List, Optional, Tuple
from uuid import UUID, uuid4
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.exceptions import NotFoundError
from app.core.events import event_bus, TaskCreated
from app.tasks.models import Task
from app.tasks.repository import task_repository
from app.tasks.schemas import TaskCreate, TaskUpdate


class TaskService:
    async def create_task(self, db: AsyncSession, org_id: UUID, data: TaskCreate, user_id: UUID) -> Task:
        task = Task(
            id=uuid4(), organization_id=org_id, title=data.title, description=data.description,
            status=data.status, priority=data.priority, assignee_id=data.assignee_id or user_id,
            owner_id=user_id, lead_id=data.lead_id, contact_id=data.contact_id,
            account_id=data.account_id, deal_id=data.deal_id, due_date=data.due_date,
            reminder_at=data.reminder_at, is_recurring=data.is_recurring,
            recurrence_rule=data.recurrence_rule, parent_task_id=data.parent_task_id,
            tags=data.tags or [], created_by=user_id,
        )
        task = await task_repository.create(db, task)
        await event_bus.publish(TaskCreated(organization_id=org_id, user_id=user_id, entity_id=task.id))
        return task

    async def get_task(self, db: AsyncSession, task_id: UUID, org_id: UUID) -> Task:
        task = await task_repository.get_by_id(db, task_id, org_id)
        if not task: raise NotFoundError("Task", task_id)
        return task

    async def list_tasks(self, db: AsyncSession, org_id: UUID, skip: int = 0, limit: int = 20,
                         search: Optional[str] = None, status: Optional[str] = None, priority: Optional[str] = None,
                         assignee_id: Optional[UUID] = None, deal_id: Optional[UUID] = None) -> Tuple[List[Task], int]:
        return await task_repository.get_multi(db, org_id, skip=skip, limit=limit, search=search, status=status,
                                               priority=priority, assignee_id=assignee_id, deal_id=deal_id)

    async def update_task(self, db: AsyncSession, task_id: UUID, org_id: UUID, data: TaskUpdate, user_id: UUID) -> Task:
        task = await self.get_task(db, task_id, org_id)
        update_data = data.model_dump(exclude_unset=True)
        if update_data.get("status") == "completed":
            update_data["completed_at"] = datetime.now(timezone.utc)
        update_data["updated_by"] = user_id
        return await task_repository.update(db, task, update_data)

    async def delete_task(self, db: AsyncSession, task_id: UUID, org_id: UUID, user_id: UUID) -> None:
        task = await self.get_task(db, task_id, org_id)
        task.is_deleted = True; task.deleted_at = datetime.now(timezone.utc); task.deleted_by = user_id
        await db.flush()


task_service = TaskService()
