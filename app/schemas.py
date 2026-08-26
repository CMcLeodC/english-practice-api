from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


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


class AnswerSubmission(BaseModel):
    question_id: int = Field(gt=0)
    answer: str = Field(min_length=1, max_length=200)

    @field_validator("answer")
    @classmethod
    def remove_surrounding_whitespace(cls, value: str) -> str:
        stripped_value = value.strip()

        if not stripped_value:
            raise ValueError("Answer cannot be empty.")

        return stripped_value


class AnswerFeedback(BaseModel):
    correct: bool
    correct_answer: str
    explanation: str
    example: str
    score: int
    answered_questions: int
    total_questions: int
    completed: bool
    next_question: QuestionPublic | None


class CategoryResult(BaseModel):
    category: str
    correct_answers: int
    total_questions: int


class MissedQuestionReview(BaseModel):
    question_id: int
    category: str
    prompt: str
    submitted_answer: str
    correct_answer: str
    explanation: str
    example: str


class SessionResults(BaseModel):
    session_id: str
    completed: bool
    score: int
    total_questions: int
    percentage: float
    categories: list[CategoryResult]
    missed_questions: list[MissedQuestionReview]


class CategoryAvailability(BaseModel):
    category: str
    question_count: int