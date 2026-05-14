-- Weekly training metrics per user — used for dashboard and AI context
select
    user_id,
    username,
    workout_week,
    count(distinct workout_date)                    as training_days,
    count(distinct exercise_id)                     as unique_exercises,
    sum(sets)                                       as total_sets,
    sum(reps)                                       as total_reps,
    round(sum(total_volume_kg)::numeric, 2)         as total_volume_kg,
    max(total_volume_kg)                            as peak_set_volume_kg
from {{ ref('silver_workouts') }}
group by user_id, username, workout_week
order by user_id, workout_week desc
