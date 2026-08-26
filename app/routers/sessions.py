from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import PracticeSession, Question, SessionQuestion
from app.schemas import QuestionPublic, SessionCreate, SessionStarted

router = APIRouter(
    prefix="/sessions",
    tags=["Practice sessions"],
)


@router.post(
    "",
    response_model=SessionStarted,
    status_code=status.HTTP_201_CREATED,
)
def create_practice_session(
    session_request: SessionCreate,
    database_session: Session = Depends(get_db),
) -> SessionStarted:
    question_query = select(Question)

    if session_request.category is not None:
        question_query = question_query.where(
            func.lower(Question.category)
            == session_request.category.lower()
        )

    selected_questions = list(
        database_session.scalars(
            question_query.order_by(func.random()).limit(
                session_request.question_count
            )
        ).all()
    )

    if len(selected_questions) < session_request.question_count:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Not enough questions are available for this request.",
        )

    practice_session = PracticeSession(
        total_questions=session_request.question_count,
        current_position=1,
    )
    database_session.add(practice_session)
    database_session.flush()

    session_entries = [
        SessionQuestion(
            session_id=practice_session.id,
            question_id=question.id,
            position=position,
        )
        for position, question in enumerate(
            selected_questions,
            start=1,
        )
    ]

    database_session.add_all(session_entries)
    database_session.commit()

    return SessionStarted(
        session_id=practice_session.id,
        total_questions=practice_session.total_questions,
        score=practice_session.score,
        question_number=practice_session.current_position,
        current_question=QuestionPublic.model_validate(
            selected_questions[0]
        ),
    )