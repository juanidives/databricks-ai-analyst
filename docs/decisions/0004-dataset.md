# 0004 — Dataset

## Status

Decided by Juani, December 2026. Handover decision D1.

## Context

The agent needs public retail data with enough business dimensions: sales, delivery, sellers and satisfaction.

| Option | What it has | Limits |
| --- | --- | --- |
| [Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) | About 100,000 real, anonymized orders from a Brazilian marketplace, 2016 to 2018 | Appears in many bootcamp portfolios |
| [Favorita](https://www.kaggle.com/competitions/store-sales-time-series-forecasting/data) | Daily sales of 54 supermarkets in Ecuador, with promotions and holidays | No customers or reviews; competition data, with republication rules to confirm |
| [Rossmann](https://www.kaggle.com/c/rossmann-store-sales) | Daily sales of 1,115 drugstores in Germany | Few business dimensions; competition data |

## Decision

Olist. Its CC BY-NC-SA 4.0 license allows non-commercial use with attribution, its context is Brazilian, and its eight tables cover orders, items, payments, reviews, customers, sellers, products and category names.

## Consequences

- The CSV files stay out of Git. They are uploaded once to a Volume, and `data/README.md` explains the download and credits Olist.
- The difference must come from the acceptance criterion and the decisions, not from the dataset (risk R7).
