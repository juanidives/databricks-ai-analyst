-- Run once in Databricks, by an administrator (decision 0028). Each part says when.
-- The bundle cannot create a catalog in Free Edition, and no project owns one: every project adds its own schemas.

-- Part 1. Before the first deploy: the catalogs.
CREATE CATALOG IF NOT EXISTS dev COMMENT 'Development. One schema per project and layer, for the data team alone';
CREATE CATALOG IF NOT EXISTS prod COMMENT 'Production. The same schemas as dev, and the only catalog that business users can enter';
CREATE CATALOG IF NOT EXISTS landing COMMENT 'Raw files of every project, exactly as downloaded. Dev and prod only read them';

-- Part 2. Before the first deploy: the owner, and who enters prod.
-- The groups are created by hand first. The person who deploys is a member of data_admin.
ALTER CATALOG dev OWNER TO `data_admin`;
ALTER CATALOG prod OWNER TO `data_admin`;
ALTER CATALOG landing OWNER TO `data_admin`;
GRANT USE CATALOG ON CATALOG prod TO `business_users`;

-- Part 3. After the first deploy to dev: the owner of its schemas and of the raw files.
ALTER SCHEMA dev.olist_bronze OWNER TO `data_admin`;
ALTER SCHEMA dev.olist_silver OWNER TO `data_admin`;
ALTER SCHEMA dev.olist_gold OWNER TO `data_admin`;
ALTER SCHEMA dev.olist_semantic OWNER TO `data_admin`;
ALTER SCHEMA dev.olist_access OWNER TO `data_admin`;
ALTER SCHEMA landing.olist OWNER TO `data_admin`;

-- Part 4. After the first deploy to prod: the owner of its schemas.
ALTER SCHEMA prod.olist_bronze OWNER TO `data_admin`;
ALTER SCHEMA prod.olist_silver OWNER TO `data_admin`;
ALTER SCHEMA prod.olist_gold OWNER TO `data_admin`;
ALTER SCHEMA prod.olist_semantic OWNER TO `data_admin`;
ALTER SCHEMA prod.olist_access OWNER TO `data_admin`;
