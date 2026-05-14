-- Raw workout logs — no transformations, just aliasing source columns
select
    id                          as workout_log_id,
    user_id,
    exercise_id,
    sets,
    reps,
    weight_kg,
    notes,
    logged_at,
    current_timestamp           as _loaded_at
from {{ source('fitpipeline', 'workout_logs') }}
