from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import List
from .answer import Answer

class QuestionBase(BaseModel):
    text: str

class QuestionCreate(QuestionBase):
    pass

class Question(QuestionBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    created_at: datetime
    answers: List[Answer] = []

class QuestionWithAnswers(Question):
    answers: List[Answer] = []