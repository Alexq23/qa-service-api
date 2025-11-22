from sqlalchemy.orm import Session
from app.models import question as models
from app.schemas import question as schemas
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class QuestionCRUD:
    def __init__(self, db: Session):
        self.db = db

    def get_questions(self, skip: int = 0, limit: int = 100) -> List[models.Question]:
        logger.info(f"Fetching questions with skip={skip}, limit={limit}")
        return self.db.query(models.Question).offset(skip).limit(limit).all()

    def get_question(self, question_id: int) -> Optional[models.Question]:
        logger.info(f"Fetching question with id={question_id}")
        return self.db.query(models.Question).filter(models.Question.id == question_id).first()

    def create_question(self, question: schemas.QuestionCreate) -> models.Question:
        logger.info("Creating new question")
        db_question = models.Question(text=question.text)
        self.db.add(db_question)
        self.db.commit()
        self.db.refresh(db_question)
        logger.info(f"Question created with id={db_question.id}")
        return db_question

    def delete_question(self, question_id: int) -> bool:
        logger.info(f"Deleting question with id={question_id}")
        db_question = self.get_question(question_id)
        if db_question:
            self.db.delete(db_question)
            self.db.commit()
            logger.info(f"Question with id={question_id} deleted")
            return True
        logger.warning(f"Question with id={question_id} not found")
        return False