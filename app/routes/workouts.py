from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/workouts", tags=["workouts"])


@router.post("/", response_model=schemas.WorkoutLogOut, status_code=201)
def log_workout(payload: schemas.WorkoutLogCreate, db: Session = Depends(get_db)):
    log = models.WorkoutLog(**payload.model_dump())
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


@router.get("/user/{user_id}", response_model=list[schemas.WorkoutLogOut])
def get_user_workouts(user_id: int, limit: int = 50, db: Session = Depends(get_db)):
    logs = (
        db.query(models.WorkoutLog)
        .filter(models.WorkoutLog.user_id == user_id)
        .order_by(models.WorkoutLog.logged_at.desc())
        .limit(limit)
        .all()
    )
    return logs


@router.get("/{workout_id}", response_model=schemas.WorkoutLogOut)
def get_workout(workout_id: int, db: Session = Depends(get_db)):
    log = db.query(models.WorkoutLog).filter(models.WorkoutLog.id == workout_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Workout not found")
    return log


@router.delete("/{workout_id}", status_code=204)
def delete_workout(workout_id: int, db: Session = Depends(get_db)):
    log = db.query(models.WorkoutLog).filter(models.WorkoutLog.id == workout_id).first()
    if not log:
        raise HTTPException(status_code=404, detail="Workout not found")
    db.delete(log)
    db.commit()
