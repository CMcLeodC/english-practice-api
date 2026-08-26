from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Question
from app.question_data import QUESTION_DATA


def seed_questions(database_session: Session) -> int:
    existing_count = database_session.scalar(
        select(func.count(Question.id))
    )

    if existing_count:
        return 0

    questions = [
        Question(**question_data)
        for question_data in QUESTION_DATA
    ]

    database_session.add_all(questions)
    database_session.commit()

    return len(questions)