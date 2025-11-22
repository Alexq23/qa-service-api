from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import answer as schemas
from app.crud.answer import AnswerCRUD

router = APIRouter(prefix="/answers", tags=["answers"])

@router.post("/questions/{question_id}/answers", response_model=schemas.Answer, status_code=status.HTTP_201_CREATED)
def create_answer(
    question_id: int,
    answer: schemas.AnswerCreate,
    db: Session = Depends(get_db)
):
    if not answer.text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Answer text cannot be empty"
        )
    
    if not answer.user_id.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User ID cannot be empty"
        )
    
    crud = AnswerCRUD(db)
    db_answer = crud.create_answer(question_id, answer)
    if db_answer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    return db_answer

@router.get("/{answer_id}", response_model=schemas.Answer)
def get_answer(answer_id: int, db: Session = Depends(get_db)):
    crud = AnswerCRUD(db)
    db_answer = crud.get_answer(answer_id)
    if db_answer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    return db_answer

@router.delete("/{answer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_answer(answer_id: int, db: Session = Depends(get_db)):
    crud = AnswerCRUD(db)
    success = crud.delete_answer(answer_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    return None