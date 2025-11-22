from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.schemas import question as schemas
from app.crud.question import QuestionCRUD

router = APIRouter(prefix="/questions", tags=["questions"])

@router.get("/", response_model=List[schemas.Question])
def get_questions(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    crud = QuestionCRUD(db)
    return crud.get_questions(skip=skip, limit=limit)

@router.post("/", response_model=schemas.Question, status_code=status.HTTP_201_CREATED)
def create_question(
    question: schemas.QuestionCreate, 
    db: Session = Depends(get_db)
):
    if not question.text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Question text cannot be empty"
        )
    
    crud = QuestionCRUD(db)
    return crud.create_question(question)

@router.get("/{question_id}", response_model=schemas.QuestionWithAnswers)
def get_question(question_id: int, db: Session = Depends(get_db)):
    crud = QuestionCRUD(db)
    db_question = crud.get_question(question_id)
    if db_question is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    return db_question

@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_question(question_id: int, db: Session = Depends(get_db)):
    crud = QuestionCRUD(db)
    success = crud.delete_question(question_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    return None