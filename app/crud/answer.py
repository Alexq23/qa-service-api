from sqlalchemy.orm import Session
from app.models import answer as models, question as question_models
from app.schemas import answer as schemas
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class AnswerCRUD:
    def __init__(self, db: Session):
        self.db = db

    def get_answer(self, answer_id: int) -> Optional[models.Answer]:
        logger.info(f"Fetching answer with id={answer_id}")
        return self.db.query(models.Answer).filter(models.Answer.id == answer_id).first()

    def get_answers_by_question(self, question_id: int) -> List[models.Answer]:
        logger.info(f"Fetching answers for question_id={question_id}")
        return self.db.query(models.Answer).filter(models.Answer.question_id == question_id).all()

    def create_answer(self, question_id: int, answer: schemas.AnswerCreate) -> Optional[models.Answer]:
        logger.info(f"Creating answer for question_id={question_id}")
        
        # Проверка существования вопроса
        question = self.db.query(question_models.Question).filter(
            question_models.Question.id == question_id
        ).first()
        
        if not question:
            logger.warning(f"Question with id={question_id} not found")
            return None
        
        db_answer = models.Answer(
            question_id=question_id,
            text=answer.text,
            user_id=answer.user_id
        )
        self.db.add(db_answer)
        self.db.commit()
        self.db.refresh(db_answer)
        logger.info(f"Answer created with id={db_answer.id}")
        return db_answer

    def delete_answer(self, answer_id: int) -> bool:
        logger.info(f"Deleting answer with id={answer_id}")
        db_answer = self.get_answer(answer_id)
        if db_answer:
            self.db.delete(db_answer)
            self.db.commit()
            logger.info(f"Answer with id={answer_id} deleted")
            return True
        logger.warning(f"Answer with id={answer_id} not found")
        return False