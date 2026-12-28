# 0015 — Owner of the raw files

## Status

Decided in December 2026. Juani approves by merging (decision 0003).

Changed by decision 0028 in December 2026: the files live in a catalog of their own, `landing`, in the Volume `files` of the schema `olist`. The target `dev` still owns the schema and the Volume.

## Context

Dev and prod read the same raw files, uploaded once. In a bundle, each target manages its own resources, and two targets cannot own the same schema or Volume.

## Decision

- The `dev` target owns the `landing` schema and the `olist` Volume. The `prod` target only reads them.
- Both are protected: the bundle refuses to destroy them.
- The `dev` target does not use the bundle's development mode, because that mode adds the user name to every schema name.

## Consequences

- The raw files exist once, with one owner.
- Prod depends on dev having been deployed at least once in the workspace.
- Schema names are the ones in the conventions, and no personal name appears in them.
