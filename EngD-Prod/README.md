# Smart Waiter: staged notebook refactor

Source-preserving first-pass split. Stages share Python variables; the combined notebook is the recommended execution entry point. No Azure operations have been run.

## How to use
1. Open combined_pipeline.ipynb and replace all YOUR_DEV_CATALOG and YOUR_WORKSPACE_USER placeholders. Set the experiment path to your actual approved workspace. Use an isolated development catalog; upload the approved session_dataset.csv to its volume first (after setup).
2. Read the write operations before enabling ALLOW_DEVELOPMENT_WRITES. The original code overwrites the sessions table, drift reference, and JSON report, appends monitoring/evaluation rows, creates experiments and registers a model and changes Candidate alias.
3. Execute cells in order. Separate notebooks are source allocations, not independent scheduled jobs: variables such as sessions_df, train_df and logistic_model_uri are shared. They are supplied so you know exactly what goes in each file; the combined notebook preserves that state.
4. Original notebook outputs and workspace user identifier are excluded. This is a structural split, not a fully validated or production-grade rewrite. No Spark/Databricks execution was performed.

## Source map
| Notebook | Responsibility | Original code |
|---|---|---|
| 00_environment_and_config | Imports, dependency checks and shared configuration. | cell 2, cell 18 §1, cell 18 §2 |
| 01_workspace_setup | Create and inspect schemas and volume. Writes require approval. | cell 3, cell 4, cell 8, cell 9 |
| 02_ingestion | Verify uploaded CSV, read it, persist unchanged imported sessions as a Delta table. | cell 10, cell 11, cell 15 |
| 03_quality_control | Inspect imported records, nulls, duplicates, target, ranges and timestamps. No cleaning is claimed. | cell 12, cell 13, cell 14 |
| 04_dataset_preparation | Load persisted Delta, validate types and split chronologically. | cell 18 §4, cell 18 §5, cell 18 §6 |
| 05_model_training | Configure MLflow, define classifiers and evaluator, train and log the three models. | cell 18 §3, cell 18 §7, cell 18 §8, cell 18 §9, cell 18 §10, cell 18 §11 |
| 06_model_evaluation | Compare metrics, confusion matrix, log artifacts, save evaluation history. | cell 18 §12, cell 18 §13, cell 18 §14, cell 18 §21 |
| 07_model_registry | Assess readiness, register exploratory candidate and verify registration. | cell 18 §15, cell 18 §16, cell 18 §17, cell 19, cell 20 |
| 08_drift_monitoring | Compute PSI, save drift results and training reference data, verify and interpret. | cell 18 §18, cell 18 §19, cell 18 §20, cell 21, cell 22, cell 23, cell 24 |
| 09_reporting | Verify evaluation history, summarize outputs and write project report. | cell 18 §22, cell 25, cell 26, cell 27, cell 28 |

## Issues intentionally not silently changed
- Negative seconds_to_first_add: investigate source event semantics; do not zero or remove these without evidence. The original ingestion retains them.
- CSV inferSchema is exploratory; define explicit types after confirming the actual schema.
- Repeated visitor IDs and label availability must be checked before interpreting chronological metrics.
- No separate validation set in the original; test metrics also inform readiness checks.
- Original model logging uses sample inputs; review data-sharing permissions before running.
- Candidate registration is unconditional in original code, even when readiness gate fails. This is not deployment approval.
- Original notebook uses pandas for 221 rows; not scalable to millions.
- Registration signature, model-run linkage and write idempotency need validation in the actual MLflow runtime.
- Cell 29 is empty and omitted.
- Cells 1, 5–7, 16–17 are preserved in exploratory_cells.ipynb, not in the primary pathway.
