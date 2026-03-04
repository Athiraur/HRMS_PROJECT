from fastapi import FastAPI
from HRmanage.database import engine,Base
from HRmanage.models import task_model

from HRmanage.routes.task_router import task_router

app = FastAPI()
app.include_router(task_router)

Base.metadata.create_all(bind = engine)


@app.get("/")
def root():
    return {"message":"HR management system running"}