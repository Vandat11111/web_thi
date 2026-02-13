from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from .. import models, database, auth
from ..schemas import (
    UserResponse, QuestionResponse, QuestionCreate,
    ExamCodeResponse, ExamCodeCreate, ExamResultResponse
)

router = APIRouter(
    prefix="/dashboard",
    tags=["dashboard"],
    dependencies=[Depends(auth.get_current_admin)]
)


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Students Management ---


@router.get("/students", response_model=List[UserResponse])
def get_students(db: Session = Depends(get_db)):
    return db.query(models.User).all()


@router.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.User).filter(
        models.User.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(student)
    db.commit()

# --- Questions Management ---


@router.get("/questions", response_model=List[QuestionResponse])
def get_dashboard_questions(db: Session = Depends(get_db)):
    return db.query(models.Question).all()


@router.post("/questions", response_model=QuestionResponse)
def create_question(question: QuestionCreate, db: Session = Depends(get_db)):
    db_question = models.Question(**question.model_dump())
    db.add(db_question)
    db.commit()
    db.refresh(db_question)
    return db_question


@router.delete("/questions/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_question(question_id: int, db: Session = Depends(get_db)):
    question = db.query(models.Question).filter(
        models.Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    db.delete(question)
    db.commit()

# --- Exam Codes Management ---


@router.get("/exam-codes", response_model=List[ExamCodeResponse])
def get_exam_codes(db: Session = Depends(get_db)):
    return db.query(models.ExamCode).all()


@router.post("/exam-codes", response_model=ExamCodeResponse)
def create_exam_code(exam_code: ExamCodeCreate, db: Session = Depends(get_db)):
    db_code = models.ExamCode(**exam_code.model_dump())
    db.add(db_code)
    db.commit()
    db.refresh(db_code)
    return db_code


@router.delete("/exam-codes/{code_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_exam_code(code_id: int, db: Session = Depends(get_db)):
    code = db.query(models.ExamCode).filter(
        models.ExamCode.id == code_id).first()
    if not code:
        raise HTTPException(status_code=404, detail="Exam Code not found")
    db.delete(code)
    db.commit()
