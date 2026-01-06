from sqlalchemy.orm import Session
from app.schemas import QuestionCreate
from app.models.models import Question,Choice


def create_question(db: Session, question: QuestionCreate):
    # create Question object
    db_q = Question(
        question_text=question.question_text,
        is_active=question.is_active
    )

    # append choices via relationship
    for choice in question.choices:
        db_q.choices.append(
            Choice(
                choice_text=choice.choice_text,
                is_correct=choice.is_correct
            )
        )

    # single add + commit
    db.add(db_q)
    db.commit()
    db.refresh(db_q)  # only once
    return db_q



def get_questions(db: Session):
    return db.query(Question).all()
