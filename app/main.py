from fastapi import FastAPI,Depends, HTTPException
from app.db import engine,Base
from app.routes.employee import router as employee_router
from app.routes.leave_request import router as leave_router
from app.sql_tasks import router as reports_router

from sqlalchemy.orm import Session
from sqlalchemy import func

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(employee_router)

app.include_router(leave_router)

app.include_router(reports_router)