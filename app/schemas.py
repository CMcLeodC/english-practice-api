from pydantic import BaseModel, ConfigDict, Field


class SessionCreate(BaseModel):
    question_count: int = Field(default=5, ge=1, le=10)
    category: str | None = Field(
        default=None,
        min_length=1,
        max_length=50,
    )


class QuestionPublic(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category: str
    exercise_type: str
    prompt: str
    options: list[str]


class SessionStarted(BaseModel):
    session_id: str
    total_questions: int
    score: int
    question_number: int
    current_question: QuestionPublic