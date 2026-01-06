from fastapi import FastAPI
from database import create_tables
from app.routes import questions, choices

app = FastAPI(root_path="/api")


@app.on_event("startup")
def on_startup():
    # create tables quickly for development; prefer alembic for production
    create_tables()


app.include_router(questions.router)
app.include_router(choices.router)


@app.get("/")
async def root():
    return {"message": "Hello World"}
