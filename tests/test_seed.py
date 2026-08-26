from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import sessionmaker

from app.database import Base
from app.models import Question
from app.seed import seed_questions


def test_seed_questions_populates_empty_database_once() -> None:
    test_engine = create_engine("sqlite://")
    Base.metadata.create_all(bind=test_engine)
    test_session_factory = sessionmaker(bind=test_engine)

    with test_session_factory() as database_session:
        first_result = seed_questions(database_session)
        second_result = seed_questions(database_session)

        question_count = database_session.scalar(
            select(func.count(Question.id))
        )

    assert first_result == 12
    assert second_result == 0
    assert question_count == 12