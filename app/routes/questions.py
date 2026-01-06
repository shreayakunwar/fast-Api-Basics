from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import QuestionCreate, QuestionRead
from app.controllers import questions as questions_ctrl
from database import get_db

router = APIRouter(prefix="/questions", tags=["questions"])


@router.post("/", response_model=QuestionRead)
def create(q: QuestionCreate, db: Session = Depends(get_db)):
    return questions_ctrl.create_question(db, q)


@router.get("/", response_model=list[QuestionRead])
def list_questions(db: Session = Depends(get_db)):
    return questions_ctrl.get_questions(db)
