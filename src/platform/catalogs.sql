-- Run once in Databricks, by an administrator, before the first deploy (decision 0028).
-- The bundle cannot create a catalog in Free Edition, and no project owns one: every project adds its own schemas.
CREATE CATALOG IF NOT EXISTS dev COMMENT 'Development. One schema per project and layer, for the data team alone';
CREATE CATALOG IF NOT EXISTS prod COMMENT 'Production. The same schemas as dev, and the only catalog that business users can enter';
CREATE CATALOG IF NOT EXISTS landing COMMENT 'Raw files of every project, exactly as downloaded. Dev and prod only read them';

-- The groups are created by hand first. The person who deploys is a member of data_admin.
ALTER CATALOG dev OWNER TO `data_admin`;
ALTER CATALOG prod OWNER TO `data_admin`;
ALTER CATALOG landing OWNER TO `data_admin`;
GRANT USE CATALOG ON CATALOG prod TO `business_users`;
