from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import ChoiceCreate, ChoiceRead
from app.controllers import choices as choices_ctrl
from database import get_db

router = APIRouter(prefix="/choices", tags=["choices"])


@router.post("/", response_model=ChoiceRead)
def create(c: ChoiceCreate, db: Session = Depends(get_db)):
    return choices_ctrl.create_choice(db, c)


@router.get("/", response_model=list[ChoiceRead])
def list_choices(db: Session = Depends(get_db)):
    return choices_ctrl.get_choices(db)
