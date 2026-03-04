from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from HRmanage.repository.task_repository import TaskRepsitory
from HRmanage.schemas.task_schema import Taskcreate
from HRmanage.database import get_db

class TaskService:
    # CREATE TASK
    @staticmethod
    def create_task(db:Session,task_data:Taskcreate):
        print("✅ Service Hit")
        return TaskRepsitory.create_task(
            db = db,
            task_data = task_data
           )
#    UPDATE TASK

    def update_task_service(db,task_id,task_data):
        return TaskRepsitory.update_task(db,task_id,task_data)
    