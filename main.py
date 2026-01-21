from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import List, Annotated
from database import engine, SessionLocal, Base
import models
from sqlalchemy.orm import Session 

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

class choiceBase(BaseModel):
    choice_text: str
    is_correct: bool

class questionBase(BaseModel):
    question_text: str
    choices: List[choiceBase]

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
db_dependency = Annotated[Session, Depends(get_db)]

@app.post("/questions/")
async def create_question(question: questionBase, db: db_dependency):
    db_question = models.Question(question_text=question.question_text)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    for choice in question.choices:
        db_choice = models.Choice(choice_text=choice.choice_text, is_correct=choice.is_correct, question_id=db_question.id)
        db.add(db_choice)
    db.commit()
    

@app.get("/questions/{question_id}")
async def get_question(question_id: int, db: db_dependency):
    db_question = db.query(models.Question).filter(models.Question.id == question_id).first()
    if not db_question:
        raise HTTPException(status_code=404, detail="Question not found")
    return db_question

@app.get('/choices/{question_id}')
async def get_choices(question_id: int, db: db_dependency):
    db_choices = db.query(models.Choice).filter(models.Choice.question_id == question_id).all()
    if not db_choices:
        raise HTTPException(status_code=404, detail="Choices not found")
    return db_choices
    