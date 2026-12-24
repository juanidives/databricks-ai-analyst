"""Create the access list and the two functions that gold uses to filter and mask (decision 0017).

Run by the access_rules job, before the first pipeline update. Safe to run again: it keeps the list and the key.
The list holds e-mails, so people are added in Databricks and never in this repository.
Argument: access schema.
"""
import secrets
import sys

from pyspark.sql import SparkSession

ACCESS = sys.argv[1]
spark = SparkSession.builder.getOrCreate()

spark.sql(f"""
CREATE TABLE IF NOT EXISTS {ACCESS}.user_access (
  user_email STRING NOT NULL COMMENT 'Databricks login, in lower case',
  role STRING NOT NULL COMMENT 'manager: only the states listed here. board: every state. technical: every state and the original customer codes',
  customer_state STRING COMMENT 'For a manager, one row per state, two letters. Empty for the other roles'
)
COMMENT 'Who sees which customer state. A person who is not here sees no customer data.'
""")

# A typing mistake must not open more than intended: a board row with a state would show every state.
if "delta.constraints.valid_role" not in {row.key for row in spark.sql(f"SHOW TBLPROPERTIES {ACCESS}.user_access").collect()}:
    spark.sql(f"""
    ALTER TABLE {ACCESS}.user_access ADD CONSTRAINT valid_role CHECK (
      (role = 'manager' AND customer_state IS NOT NULL) OR (role IN ('board', 'technical') AND customer_state IS NULL)
    )
    """)

# The key never leaves this table. Without it, anyone could rebuild the masked codes from the public Olist files.
spark.sql(f"""
CREATE TABLE IF NOT EXISTS {ACCESS}.mask_key (key STRING NOT NULL COMMENT 'Secret text mixed into every masked code')
COMMENT 'One row. Changing it changes every masked code.'
""")
if spark.table(f"{ACCESS}.mask_key").isEmpty():
    spark.createDataFrame([(secrets.token_hex(32),)], "key STRING").write.mode("append").saveAsTable(f"{ACCESS}.mask_key")

# Whoever runs this job also runs the checks of gold, which need every state and the original codes.
spark.sql(f"""
MERGE INTO {ACCESS}.user_access AS a
USING (SELECT current_user() AS user_email, 'technical' AS role) AS me
ON a.user_email = me.user_email AND a.role = me.role
WHEN NOT MATCHED THEN INSERT (user_email, role) VALUES (me.user_email, me.role)
""")

spark.sql(f"""
CREATE OR REPLACE FUNCTION {ACCESS}.can_see_state(state STRING)
RETURNS BOOLEAN
COMMENT 'True when the person who queries may see customers of this state'
RETURN EXISTS (
    SELECT 1 FROM {ACCESS}.user_access
    WHERE user_email = current_user() AND role IN ('board', 'technical')
  ) OR EXISTS (
    SELECT 1 FROM {ACCESS}.user_access
    WHERE user_email = current_user() AND role = 'manager' AND customer_state = state
  )
""")

# The same code always gives the same masked code, so people can still be counted and tables still join.
spark.sql(f"""
CREATE OR REPLACE FUNCTION {ACCESS}.mask_code(code STRING)
RETURNS STRING
COMMENT 'The original code for the technical role, another code for everyone else'
RETURN CASE
  WHEN EXISTS (
    SELECT 1 FROM {ACCESS}.user_access
    WHERE user_email = current_user() AND role = 'technical'
  ) THEN code
  ELSE sha2(concat((SELECT max(key) FROM {ACCESS}.mask_key), code), 256)
END
""")

print("Access list, key and functions are ready")
