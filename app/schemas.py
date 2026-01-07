from pydantic import BaseModel
from typing import Optional, List


class ChoiceCreate(BaseModel):
    choice_text: str
    is_correct: Optional[bool] = False
    question_id: Optional[int] = None


class ChoiceRead(BaseModel):
    id: int
    choice_text: str
    is_correct: bool
    question_id: int
    model_config = {"from_attributes": True}

    


class QuestionCreate(BaseModel):
    question_text: str
    is_active: Optional[bool] = True
    choices: Optional[list[ChoiceCreate]] = []


class QuestionRead(BaseModel):
    id: int
    question_text: str
    is_active: bool
    choices: Optional[list[ChoiceRead]] = []
    
    model_config = {"from_attributes": True}

    
