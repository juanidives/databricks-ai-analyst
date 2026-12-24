CREATE OR REFRESH MATERIALIZED VIEW ${silver_schema}.product_category_name_translation (
  -- A translation needs both names.
  CONSTRAINT has_names EXPECT (
    product_category_name IS NOT NULL AND product_category_name_english IS NOT NULL
  ) ON VIOLATION FAIL UPDATE
)
COMMENT 'One row per category, with its English name.'
AS SELECT
  trim(product_category_name) AS product_category_name,
  trim(product_category_name_english) AS product_category_name_english
FROM ${bronze_schema}.product_category_name_translation
-- Two categories have products and no English name in the source. The agent answers in English, so they are added here.
UNION ALL
SELECT * FROM VALUES
  ('pc_gamer', 'gaming_computers'),
  ('portateis_cozinha_e_preparadores_de_alimentos', 'portable_kitchen_and_food_preparation');
