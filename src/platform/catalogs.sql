-- Run in Databricks, by an administrator (decision 0028). Each part says when.
-- The bundle cannot create a catalog in Free Edition, and no project owns one: every project adds its own schema.

-- Part 1. Before the first deploy: the catalogs, one per environment and layer.
CREATE CATALOG IF NOT EXISTS dev_bronze COMMENT 'Development. Faithful copy of the files. One schema per project';
CREATE CATALOG IF NOT EXISTS dev_silver COMMENT 'Development. Clean, typed data. One schema per project';
CREATE CATALOG IF NOT EXISTS dev_gold COMMENT 'Development. Star schemas, for the data team. One schema per project';
CREATE CATALOG IF NOT EXISTS dev_semantic COMMENT 'Development. Official KPIs, as metric views, and the views next to them. One schema per project';
CREATE CATALOG IF NOT EXISTS dev_access COMMENT 'Development. Who sees what. Holds e-mails, so it is never shared. One schema per project';
CREATE CATALOG IF NOT EXISTS prod_bronze COMMENT 'Production. Faithful copy of the files. One schema per project';
CREATE CATALOG IF NOT EXISTS prod_silver COMMENT 'Production. Clean, typed data. One schema per project';
CREATE CATALOG IF NOT EXISTS prod_gold COMMENT 'Production. Star schemas, for the data team. One schema per project';
CREATE CATALOG IF NOT EXISTS prod_semantic COMMENT 'Production. Official KPIs, as metric views, and the views next to them. One schema per project';
CREATE CATALOG IF NOT EXISTS prod_access COMMENT 'Production. Who sees what. Holds e-mails, so it is never shared. One schema per project';
CREATE CATALOG IF NOT EXISTS landing COMMENT 'Raw files of every project, exactly as downloaded. Dev and prod only read them';

-- Part 2. Before the first deploy: the owner, and the only catalog that business users can enter (decision 0031).
-- The groups are created by hand first. The person who deploys is a member of data_admin.
ALTER CATALOG dev_bronze OWNER TO `data_admin`;
ALTER CATALOG dev_silver OWNER TO `data_admin`;
ALTER CATALOG dev_gold OWNER TO `data_admin`;
ALTER CATALOG dev_semantic OWNER TO `data_admin`;
ALTER CATALOG dev_access OWNER TO `data_admin`;
ALTER CATALOG prod_bronze OWNER TO `data_admin`;
ALTER CATALOG prod_silver OWNER TO `data_admin`;
ALTER CATALOG prod_gold OWNER TO `data_admin`;
ALTER CATALOG prod_semantic OWNER TO `data_admin`;
ALTER CATALOG prod_access OWNER TO `data_admin`;
ALTER CATALOG landing OWNER TO `data_admin`;
-- One line per project, for the group business_<project>.
GRANT USE CATALOG ON CATALOG prod_semantic TO `business_olist`;

-- Part 3. After the first deploy to dev: the owner of its schemas and of the raw files.
ALTER SCHEMA dev_bronze.olist OWNER TO `data_admin`;
ALTER SCHEMA dev_silver.olist OWNER TO `data_admin`;
ALTER SCHEMA dev_gold.olist OWNER TO `data_admin`;
ALTER SCHEMA dev_semantic.olist OWNER TO `data_admin`;
ALTER SCHEMA dev_access.olist OWNER TO `data_admin`;
ALTER SCHEMA landing.olist OWNER TO `data_admin`;

-- Part 4. After the first deploy to prod: the owner of its schemas.
ALTER SCHEMA prod_bronze.olist OWNER TO `data_admin`;
ALTER SCHEMA prod_silver.olist OWNER TO `data_admin`;
ALTER SCHEMA prod_gold.olist OWNER TO `data_admin`;
ALTER SCHEMA prod_semantic.olist OWNER TO `data_admin`;
ALTER SCHEMA prod_access.olist OWNER TO `data_admin`;
