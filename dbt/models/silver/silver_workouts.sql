-- Cleaned and enriched workout logs joined with exercise metadata
with logs as (
    select * from {{ ref('bronze_workout_logs') }}
),

exercises as (
    select
        id          as exercise_id,
        name        as exercise_name,
        muscle_groups,
        equipment
    from {{ source('fitpipeline', 'exercises') }}
),

users as (
    select
        id          as user_id,
        username
    from {{ source('fitpipeline', 'users') }}
)

select
    l.workout_log_id,
    l.user_id,
    u.username,
    l.exercise_id,
    e.exercise_name,
    e.muscle_groups,
    e.equipment,
    l.sets,
    l.reps,
    l.weight_kg,
    coalesce(l.sets * l.reps * l.weight_kg, 0)     as total_volume_kg,
    l.notes,
    date_trunc('day', l.logged_at)::date            as workout_date,
    date_trunc('week', l.logged_at)::date           as workout_week,
    l.logged_at,
    l._loaded_at
from logs l
left join exercises e using (exercise_id)
left join users u using (user_id)
