# Data

The project uses the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce): about 100,000 real, anonymized orders from a Brazilian marketplace, placed between 2016 and 2018.

Credit: Olist. License: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), non-commercial use with attribution. The files are not in this repository.

## Files

| File | Size in bytes (downloaded in December 2026) |
| --- | --- |
| `olist_customers_dataset.csv` | 9,033,957 |
| `olist_order_items_dataset.csv` | 15,438,671 |
| `olist_order_payments_dataset.csv` | 5,777,138 |
| `olist_order_reviews_dataset.csv` | 14,451,670 |
| `olist_orders_dataset.csv` | 17,654,914 |
| `olist_products_dataset.csv` | 2,379,446 |
| `olist_sellers_dataset.csv` | 174,703 |
| `product_category_name_translation.csv` | 2,613 |

The download also holds `olist_geolocation_dataset.csv`. The project does not use it: customer and seller tables already carry the state.

## Load the files

1. Download the zip from Kaggle and extract it into `data/`. Git ignores everything there except this file. Do not open the files in a spreadsheet program: saving them would change them.
2. Create the schemas and the Volume. The catalogs come first, in step 2 of the [README](../README.md#-reproduce-it):

   ```bash
   databricks bundle validate -t dev --profile <profile>
   databricks bundle deploy -t dev --profile <profile>
   ```

   These commands also run `scripts/prebuild.py` on your machine, which needs [uv](https://docs.astral.sh/uv/).

   The first deploy ends with an expected error: Databricks creates the agent only after its KPIs exist. Go on, and step 4 of the README deploys again.

3. Upload the eight files, one command per file:

   ```bash
   databricks fs cp data/olist_orders_dataset.csv dbfs:/Volumes/landing/olist/files/ --profile <profile>
   ```

4. Compare the sizes with the table above:

   ```bash
   databricks fs ls dbfs:/Volumes/landing/olist/files --long --profile <profile>
   ```
