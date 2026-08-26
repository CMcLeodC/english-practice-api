from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Question
from app.schemas import CategoryAvailability

router = APIRouter(
    prefix="/questions",
    tags=["Questions"],
)


@router.get(
    "/categories",
    response_model=list[CategoryAvailability],
)
def list_question_categories(
    database_session: Session = Depends(get_db),
) -> list[CategoryAvailability]:
    category_rows = database_session.execute(
        select(
            Question.category,
            func.count(Question.id),
        )
        .group_by(Question.category)
        .order_by(Question.category)
    ).all()

    return [
        CategoryAvailability(
            category=category,
            question_count=question_count,
        )
        for category, question_count in category_rows
    ]