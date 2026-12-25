"""Create or replace one metric view per YAML file in this folder. Run by the metric_views job.

The YAML files are the KPI dictionary: a KPI changes there and nowhere else.
Arguments: this folder in the workspace, gold schema, semantic schema.
"""
import sys
from pathlib import Path
from string import Template

from pyspark.sql import SparkSession

FOLDER, GOLD, SEMANTIC = sys.argv[1:4]
spark = SparkSession.builder.getOrCreate()

for file in sorted(Path(FOLDER).glob("*.metric_view.yaml")):
    name = file.name.removesuffix(".metric_view.yaml")
    definition = Template(file.read_text(encoding="utf-8")).substitute(gold_schema=GOLD)
    spark.sql(f"CREATE OR REPLACE VIEW {SEMANTIC}.{name} WITH METRICS LANGUAGE YAML AS $$\n{definition}\n$$")
    print(f"{name}: ready")
