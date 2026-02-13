from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


# --- User / Student Schemas ---
class UserBase(BaseModel):
    full_name: str
    sbd: str


class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True


# --- Question Schemas ---
class QuestionBase(BaseModel):
    content: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_option: str


class QuestionCreate(QuestionBase):
    pass


class QuestionResponse(QuestionBase):
    id: int
    # Admin gets to see correct_option, so we inherit from Base which has it.

    class Config:
        from_attributes = True


class QuestionResponseClient(BaseModel):
    """Schema for Students (hides correct_option)"""
    id: int
    content: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str

    class Config:
        from_attributes = True


# --- Exam Result Schemas ---
class SubmitRequest(BaseModel):
    user_id: int
    answers: dict  # {question_id: selected_option}


class SubmitResponse(BaseModel):
    score: int
    total: int


class ExamResultResponse(BaseModel):
    id: int
    user_id: int
    score: int
    submitted_at: datetime

    class Config:
        from_attributes = True


# --- Admin / Auth Schemas ---
class AdminCreate(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None


# --- Exam Code Schemas ---
class ExamCodeBase(BaseModel):
    code: str
    subject: str
    is_active: int = 1


class ExamCodeCreate(ExamCodeBase):
    pass


class ExamCodeResponse(ExamCodeBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
