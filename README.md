# English Practice API

A FastAPI backend service for creating interactive advanced-English practice sessions.

The API selects questions, protects correct answers until submission, validates responses, tracks session progress and returns final results with category performance and missed-answer review.

## Why I Built It

This project translates a real language-learning requirement into a small backend service.

It complements my browser-based teaching tools while focusing specifically on backend development: API design, server-side business rules, relational data modelling, validation, persistence, testing, migrations and containerisation.

## Intended Users

- English learners practising advanced vocabulary, grammar, idioms and phrasal verbs
- Teachers building lightweight classroom or homework activities
- Frontend developers who need a structured English-practice API

## Main Features

- Randomised practice sessions
- Between 1 and 10 questions per session
- Optional category filtering
- Correct answers hidden before submission
- Server-side answer validation
- Immediate feedback, explanations and example sentences
- Persistent session progress and scoring
- Protection against answering the wrong question or resubmitting a completed session
- Final percentage and category breakdown
- Review of missed questions
- Automatic OpenAPI documentation
- Database migrations with Alembic
- Docker deployment with automatic migration and health checks
- 17 automated tests

## Technologies

- Python 3.10
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- Alembic
- pytest
- Ruff
- Docker
- Uvicorn

## Live API

- [Interactive API documentation](https://english-practice-api-a8mu.onrender.com/docs)
- [Health check](https://english-practice-api-a8mu.onrender.com/health)

The API is hosted on Render's free tier, so the first request after a period of inactivity may take longer while the service starts. The current deployment uses SQLite and ephemeral storage, meaning practice-session data can reset when the service restarts or redeploys.


## API Workflow

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health` | Verify service health |
| `GET` | `/questions/categories` | List categories and available question counts |
| `POST` | `/sessions` | Create a random practice session |
| `POST` | `/sessions/{session_id}/answers` | Submit and validate the current answer |
| `GET` | `/sessions/{session_id}/results` | Retrieve final results and missed-answer review |

Interactive documentation is available at:

```text
http://127.0.0.1:8000/docs
```

Alternative ReDoc documentation is available at:

```text
http://127.0.0.1:8000/redoc
```

## Example: Create a Session

Request:

```http
POST /sessions
Content-Type: application/json
```

```json
{
  "question_count": 3,
  "category": "Idioms"
}
```

Response:

```json
{
  "session_id": "4acbc16f-8563-4055-babf-173f432f581c",
  "total_questions": 3,
  "score": 0,
  "question_number": 1,
  "current_question": {
    "id": 1,
    "category": "Idioms",
    "exercise_type": "choose_meaning",
    "prompt": "Question prompt",
    "options": [
      "Option one",
      "Option two",
      "Option three",
      "Option four"
    ]
  }
}
```

The response deliberately excludes the correct answer, explanation and example.

## Example: Submit an Answer

Request:

```http
POST /sessions/{session_id}/answers
Content-Type: application/json
```

```json
{
  "question_id": 1,
  "answer": "Option one"
}
```

After submission, the response reveals whether the answer was correct, provides the explanation and returns the next question when available.

## Running Locally

Clone the repository:

```bash
git clone git@github.com:CMcLeodC/english-practice-api.git
cd english-practice-api
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
```

Apply the database migration:

```bash
alembic upgrade head
```

Start the API:

```bash
python -m uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

The original question bank is automatically inserted when the application starts with an empty database.

## Running the Tests

```bash
python -m pytest -q -W error
```

Run the linter:

```bash
ruff check .
```

The test suite covers:

- health responses;
- question-bank integrity;
- database seeding;
- session creation;
- answer protection;
- correct and incorrect scoring;
- progression to the next question;
- invalid options and question IDs;
- completed-session protection;
- category summaries;
- missed-answer review;
- incomplete and unknown sessions.

Tests use an isolated in-memory database and do not modify the local development database.

## Running with Docker

Build the production image:

```bash
docker build -t english-practice-api .
```

Run the container:

```bash
docker run --rm -p 8000:8000 english-practice-api
```

The container:

1. applies the latest Alembic migration;
2. seeds the question bank when necessary;
3. starts Uvicorn;
4. exposes a Docker health check through `/health`.

## Database Configuration

SQLite is used by default:

```text
sqlite:///./english_practice.db
```

A different SQLAlchemy database URL can be supplied through the `DATABASE_URL` environment variable.

Local database files and environment files are excluded from Git.

## Question Data

The application currently contains 12 original advanced-English questions across four categories:

- Advanced vocabulary
- Grammar
- Idioms
- Phrasal verbs

Each question contains:

```python
{
    "category": str,
    "exercise_type": str,
    "prompt": str,
    "options": list[str],
    "correct_answer": str,
    "explanation": str,
    "example": str,
}
```

Automated integrity tests ensure that every question has four unique options and exactly one available correct answer.

## Project Structure

```text
english-practice-api/
├── alembic/
│   └── versions/
├── app/
│   ├── routers/
│   │   ├── questions.py
│   │   └── sessions.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   ├── question_data.py
│   ├── schemas.py
│   └── seed.py
├── tests/
├── .dockerignore
├── .gitignore
├── alembic.ini
├── Dockerfile
├── pyproject.toml
├── requirements.txt
└── requirements-dev.txt
```

## Design Decisions

- Correct answers are never returned with unanswered questions.
- Scoring is performed by the backend rather than trusted to a client.
- Session questions are stored in a linking table to preserve their order and answer state.
- Database seeding is idempotent, preventing duplicate question data.
- Request and response models provide validation and clear API contracts.
- SQLite keeps the local MVP easy to run, while `DATABASE_URL` allows later database changes.
- Optional product features were kept outside the MVP to preserve a focused scope.

## Possible Future Improvements

- PostgreSQL deployment
- User accounts and saved learning history
- Additional question banks and difficulty levels
- Teacher-created question sets
- Rate limiting
- Authentication for administrative endpoints
- Integration with a dedicated browser frontend
- Continuous integration through GitHub Actions

## What This Project Demonstrates

- Designing REST API contracts
- Implementing backend business rules
- Relational database modelling
- SQLAlchemy session and relationship management
- Pydantic request and response validation
- Alembic migration workflows
- Isolated API and persistence testing
- Docker-based deployment
- Translating an educational need into a working technical service

## Content Notice

All practice questions and example sentences are original.

This is an independent educational portfolio project. It is not affiliated with Cambridge University Press & Assessment or any other examination board, and it does not contain official examination material.
