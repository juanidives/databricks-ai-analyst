"""Create or replace the views of the semantic layer from the files in this folder. Run by the metric_views job.

The YAML files are the KPI dictionary: a KPI changes there and nowhere else. A .view.sql file is a view without KPIs.
The data team owns every view, not a person (decision 0031).
Arguments: this folder in the workspace, gold schema, semantic schema, group of the data team.
"""
import sys
from pathlib import Path
from string import Template

from pyspark.sql import SparkSession

FOLDER, GOLD, SEMANTIC, DATA_TEAM = sys.argv[1:5]
spark = SparkSession.builder.getOrCreate()


def give_to_data_team(name):
    # Every time, because Databricks does not document who owns a view after it is replaced.
    spark.sql(f"ALTER VIEW {SEMANTIC}.{name} OWNER TO `{DATA_TEAM}`")
    print(f"{name}: ready")


for file in sorted(Path(FOLDER).glob("*.metric_view.yaml")):
    name = file.name.removesuffix(".metric_view.yaml")
    definition = Template(file.read_text(encoding="utf-8")).substitute(gold_schema=GOLD)
    spark.sql(f"CREATE OR REPLACE VIEW {SEMANTIC}.{name} WITH METRICS LANGUAGE YAML AS $$\n{definition}\n$$")
    give_to_data_team(name)

for file in sorted(Path(FOLDER).glob("*.view.sql")):
    spark.sql(Template(file.read_text(encoding="utf-8")).substitute(gold_schema=GOLD, semantic_schema=SEMANTIC))
    give_to_data_team(file.name.removesuffix(".view.sql"))
