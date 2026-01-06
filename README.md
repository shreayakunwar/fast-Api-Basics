# FastAPI Questions/Choices API

This project provides a simple Questions and Choices REST API using FastAPI and SQLAlchemy.

Structure:
- `app/models` - SQLAlchemy models
- `app/schemas.py` - Pydantic schemas
- `app/controllers` - business logic / DB operations
- `app/routes` - APIRouter endpoints
- `migrations` - Alembic migration environment

Quick start (dev):
1. Install dependencies: `pip install -r requirements.txt`
2. Create DB (Postgres) and update `alembic.ini` and `database.py` if needed.
3. Run migrations: `alembic upgrade head` (or `python -c "from database import create_tables; create_tables()"` for quick create)
4. Start dev server: `uvicorn main:app --reload --port 8000`

Endpoints:
- POST /questions/ -> create question (body: `{ "question_text": "..." }`)
- GET /questions/ -> list questions
- POST /choices/ -> create choice (body: `{ "choice_text":"...", "is_correct": false, "question_id": 1 }`)
- GET /choices/ -> list choices
