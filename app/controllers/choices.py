from sqlalchemy.orm import Session
from app.schemas import ChoiceCreate
from app.models.models import Choice, Question
from fastapi import HTTPException


def create_choice(db: Session, choice: ChoiceCreate):
    # ensure question exists
    q = db.query(Question).filter(Question.id == choice.question_id).first()
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    db_c = Choice(choice_text=choice.choice_text, is_correct=choice.is_correct, question_id=choice.question_id)
    db.add(db_c)
    db.commit()
    db.refresh(db_c)
    return db_c


def get_choices(db: Session):
    return db.query(Choice).all()
