from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from typing import List

from database import SessionLocal, engine
import models

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="MCP Placement Prototype")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class PlanRequest(BaseModel):
    user_id: int
    role: str

class TestSubmitRequest(BaseModel):
    user_id: int
    role: str
    user_answers: List[str]
    correct_answers: List[str]

def generate_plan(role_name: str):
    plans = {
        "SDE": [
            "Revise Data Structures",
            "Practice 20",
        ]
    }

