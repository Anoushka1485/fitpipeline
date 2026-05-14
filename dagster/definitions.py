from dagster import Definitions, load_assets_from_modules
from dagster_dbt import DbtCliResource
from dagster.assets import ingest, transform
import os

dbt_resource = DbtCliResource(project_dir=os.path.abspath("../dbt"))

all_assets = load_assets_from_modules([ingest, transform])

defs = Definitions(
    assets=all_assets,
    resources={"dbt": dbt_resource},
)
