from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import PracticeSession, Question, SessionQuestion
from app.schemas import (
    AnswerFeedback,
    AnswerSubmission,
    QuestionPublic,
    SessionCreate,
    SessionStarted,
)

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


@router.post(
    "/{session_id}/answers",
    response_model=AnswerFeedback,
)
def submit_answer(
    session_id: str,
    answer_submission: AnswerSubmission,
    database_session: Session = Depends(get_db),
) -> AnswerFeedback:
    practice_session = database_session.get(
        PracticeSession,
        session_id,
    )

    if practice_session is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Practice session not found.",
        )

    if practice_session.completed:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This practice session is already complete.",
        )

    current_entry = database_session.scalar(
        select(SessionQuestion).where(
            SessionQuestion.session_id == practice_session.id,
            SessionQuestion.position
            == practice_session.current_position,
        )
    )

    if current_entry is None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="The practice session has no current question.",
        )

    current_question = current_entry.question

    if answer_submission.question_id != current_question.id:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This is not the current question.",
        )

    if current_entry.answered:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="This question has already been answered.",
        )

    available_answers = {
        option.casefold(): option
        for option in current_question.options
    }
    submitted_answer_key = answer_submission.answer.casefold()

    if submitted_answer_key not in available_answers:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Answer must be one of the available options.",
        )

    submitted_answer = available_answers[submitted_answer_key]
    is_correct = (
        submitted_answer.casefold()
        == current_question.correct_answer.casefold()
    )

    current_entry.answered = True
    current_entry.submitted_answer = submitted_answer
    current_entry.is_correct = is_correct

    if is_correct:
        practice_session.score += 1

    next_question: QuestionPublic | None = None

    if current_entry.position == practice_session.total_questions:
        practice_session.completed = True
    else:
        practice_session.current_position += 1

        next_entry = database_session.scalar(
            select(SessionQuestion).where(
                SessionQuestion.session_id == practice_session.id,
                SessionQuestion.position
                == practice_session.current_position,
            )
        )

        if next_entry is None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="The practice session has no next question.",
            )

        next_question = QuestionPublic.model_validate(
            next_entry.question
        )

    database_session.commit()

    return AnswerFeedback(
        correct=is_correct,
        correct_answer=current_question.correct_answer,
        explanation=current_question.explanation,
        example=current_question.example,
        score=practice_session.score,
        answered_questions=current_entry.position,
        total_questions=practice_session.total_questions,
        completed=practice_session.completed,
        next_question=next_question,
    )