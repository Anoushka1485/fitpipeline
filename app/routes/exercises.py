from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/exercises", tags=["exercises"])


@router.get("/", response_model=list[schemas.ExerciseOut])
def list_exercises(
    muscle_group: str | None = Query(None),
    equipment: str | None = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(models.Exercise)
    if equipment:
        query = query.filter(models.Exercise.equipment == equipment)
    return query.all()


@router.get("/{exercise_id}", response_model=schemas.ExerciseOut)
def get_exercise(exercise_id: int, db: Session = Depends(get_db)):
    from fastapi import HTTPException
    ex = db.query(models.Exercise).filter(models.Exercise.id == exercise_id).first()
    if not ex:
        raise HTTPException(status_code=404, detail="Exercise not found")
    return ex
