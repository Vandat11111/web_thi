from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, database
from pydantic import BaseModel
from typing import List

router = APIRouter()

# Pydantic Schemas


class UserCreate(BaseModel):
    full_name: str
    sbd: str


class UserResponse(UserCreate):
    id: int

    class Config:
        from_attributes = True


class QuestionResponse(BaseModel):
    id: int
    content: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    # Không trả về đáp án đúng cho client


class SubmitRequest(BaseModel):
    user_id: int
    answers: dict  # {question_id: selected_option}


class SubmitResponse(BaseModel):
    score: int
    total: int

# Dependency


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/users", response_model=UserResponse)
def create_or_get_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.sbd == user.sbd).first()
    if db_user:
        return db_user
    new_user = models.User(full_name=user.full_name, sbd=user.sbd)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@router.get("/questions", response_model=List[QuestionResponse])
def get_questions(db: Session = Depends(get_db)):
    # Lấy tất cả câu hỏi. Trong thực tế có thể lấy ngẫu nhiên.
    questions = db.query(models.Question).all()
    # Nếu chưa có câu hỏi nào trong DB, tạo dữ liệu mẫu (cho mục đích demo/dev)
    if not questions:
        sample_questions = [
            models.Question(content="HTML là viết tắt của?", option_a="Hyper Text Markup Language", option_b="High Text Machine Language",
                            option_c="Hyperlinks and Text Markup Language", option_d="Home Tool Markup Language", correct_option="A"),
            models.Question(content="CSS dùng để làm gì?", option_a="Tạo nội dung", option_b="Tạo cơ sở dữ liệu",
                            option_c="Trang trí giao diện", option_d="Lập trình server", correct_option="C"),
            models.Question(content="JavaScript chạy ở đâu?", option_a="Server",
                            option_b="Trình duyệt", option_c="Database", option_d="BIOS", correct_option="B"),
        ]
        db.add_all(sample_questions)
        db.commit()
        questions = db.query(models.Question).all()

    return questions


@router.post("/submit", response_model=SubmitResponse)
def submit_exam(submit_data: SubmitRequest, db: Session = Depends(get_db)):
    questions = db.query(models.Question).all()
    score = 0
    total = len(questions)

    # Tạo map câu trả lời đúng
    correct_answers = {str(q.id): q.correct_option for q in questions}

    for q_id, selected in submit_data.answers.items():
        if str(q_id) in correct_answers and correct_answers[str(q_id)] == selected:
            score += 1

    # Lưu kết quả
    result = models.ExamResult(user_id=submit_data.user_id, score=score)
    db.add(result)
    db.commit()

    return {"score": score, "total": total}
