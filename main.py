# from fastapi import FastAPI

# from models.database import Base, engine

# from routers.auth import router as auth_router
# from routers.task import router as task_router

# from models.user import User

# from models.task import Task

# Base.metadata.create_all(bind=engine)

# app = FastAPI()

# app.include_router(auth_router)
# app.include_router(task_router)


# @app.get("/")
# def home():

#     return {
#         "message": "Phase 4 Day 1"
#     }








from fastapi import FastAPI
import logging

from models.database import Base, engine
from routers.auth import router as auth_router
from routers.task import router as task_router

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart Task Manager API")

app.include_router(auth_router)
app.include_router(task_router)


@app.get("/")
def home():
    logging.info("Home endpoint accessed")
    return {"message": "Smart Task Manager API is running"}