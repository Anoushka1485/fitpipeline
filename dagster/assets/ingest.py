from dagster import asset, AssetExecutionContext
import duckdb
import os


@asset(group_name="bronze", compute_kind="python")
def bronze_raw_workouts(context: AssetExecutionContext):
    """Pulls raw workout logs from Postgres and writes to DuckDB bronze layer."""
    db_path = os.getenv("DUCKDB_PATH", "./data/fitpipeline.duckdb")
    pg_url = os.getenv("DATABASE_URL")

    con = duckdb.connect(db_path)
    con.execute("INSTALL postgres; LOAD postgres;")
    con.execute(f"""
        CREATE OR REPLACE TABLE bronze_workout_logs AS
        SELECT * FROM postgres_scan('{pg_url}', 'public', 'workout_logs')
    """)

    count = con.execute("SELECT count(*) FROM bronze_workout_logs").fetchone()[0]
    context.log.info(f"Ingested {count} workout log rows into bronze layer")
    con.close()
