-- Per-user muscle group frequency over the last 30 days
-- Surfaces imbalances (e.g. too much chest, no posterior chain)
with recent as (
    select *
    from {{ ref('silver_workouts') }}
    where workout_date >= current_date - interval '30 days'
),

exploded as (
    select
        user_id,
        username,
        workout_date,
        jsonb_array_elements_text(muscle_groups::jsonb) as muscle_group
    from recent
)

select
    user_id,
    username,
    muscle_group,
    count(*)                    as session_count,
    max(workout_date)           as last_trained
from exploded
group by user_id, username, muscle_group
order by user_id, session_count desc
