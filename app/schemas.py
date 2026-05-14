from datetime import datetime
from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    username: str
    email: EmailStr


class UserOut(BaseModel):
    id: int
    username: str
    email: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ExerciseOut(BaseModel):
    id: int
    name: str
    muscle_groups: list[str]
    equipment: str
    instructions: str | None

    model_config = {"from_attributes": True}


class WorkoutLogCreate(BaseModel):
    user_id: int
    exercise_id: int
    sets: int
    reps: int
    weight_kg: float | None = None
    notes: str | None = None


class WorkoutLogOut(BaseModel):
    id: int
    user_id: int
    exercise_id: int
    sets: int
    reps: int
    weight_kg: float | None
    notes: str | None
    logged_at: datetime

    model_config = {"from_attributes": True}


class AIQueryRequest(BaseModel):
    user_id: int
    question: str


class AIQueryResponse(BaseModel):
    answer: str
    context_used: list[str]
