from fastapi import FastAPI
from app.routes import workouts, users, exercises

app = FastAPI(
    title="FitPipeline API",
    description="Workout tracking + analytics platform with AI-powered insights",
    version="0.1.0",
)

app.include_router(users.router)
app.include_router(workouts.router)
app.include_router(exercises.router)


@app.get("/health")
def health():
    return {"status": "ok"}
