from dagster import asset, AssetExecutionContext
from dagster_dbt import DbtCliResource, dbt_assets
import os

DBT_PROJECT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../dbt"))


@asset(group_name="silver", deps=["bronze_raw_workouts"], compute_kind="dbt")
def silver_workouts(context: AssetExecutionContext, dbt: DbtCliResource):
    """Runs dbt silver layer transformations."""
    dbt.cli(["run", "--select", "silver"], context=context).wait()


@asset(group_name="gold", deps=["silver_workouts"], compute_kind="dbt")
def gold_metrics(context: AssetExecutionContext, dbt: DbtCliResource):
    """Runs dbt gold layer aggregations."""
    dbt.cli(["run", "--select", "gold"], context=context).wait()


@asset(group_name="gold", deps=["gold_metrics"], compute_kind="dbt")
def dbt_tests(context: AssetExecutionContext, dbt: DbtCliResource):
    """Runs dbt data quality tests across all layers."""
    dbt.cli(["test"], context=context).wait()
