# Sales ETL Pipeline (Python, pandas, SQLite)

A small, tested ETL pipeline that cleans a messy sales CSV, rejects bad rows instead of crashing, and loads the result into SQLite with an idempotent load. Built in the first 10 days of a hands-on data engineering plan.

## The problem

Raw sales exports are messy. This sample file has duplicate `order_id`s, a missing price, and prices stored as text with a `$` sign (`"$1,234.50"`). The pipeline turns that into clean, validated, queryable data.

## What it does

```mermaid
flowchart LR
    A[sales.csv] --> B[Schema check]
    B --> C[Clean prices]
    C --> D[Drop duplicate order_ids]
    D --> E{Valid price?}
    E -- no --> F[rejected_sales.csv]
    E -- yes --> G[Quality checks]
    G --> H[cleaned_sales.csv]
    G --> I[(SQLite: sales)]
    G --> J[summary.csv]
```

1. **Extract:** read `sales.csv` with pandas.
2. **Validate schema:** fail fast if expected columns are missing or renamed (`checks.py`).
3. **Transform:** convert `"$1,234.50"` to `1234.5` (`clean_up`), remove duplicate `order_id`s keeping the latest row. Helper functions `parseit` (tries four date formats) and `dupe` are included and unit-tested.
4. **Reject bad rows:** rows with unparseable prices go to `rejected_sales.csv` and a warning is logged.
5. **Quality checks:** assert no blank or duplicate `order_id` and no non-positive prices before loading.
6. **Load:** write to SQLite with `INSERT OR REPLACE` on the primary key, so re-running the pipeline never creates duplicates.
7. **Summarize and log:** write `summary.csv` (orders, total revenue, average order value) and log rows read, duplicates removed, rejected and written to `etl.log`.

## Tests

`pytest` covers price parsing, date parsing, de-duplication, and the schema and quality checks (they must raise on duplicate IDs and renamed columns).

```bash
pytest
```

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python etl.py
```

Outputs: `cleaned_sales.csv`, `rejected_sales.csv`, `summary.csv`, `pipeline.db`, `etl.log`.

## Files

| File | Purpose |
|---|---|
| `etl.py` | cleaning functions, SQLite load, summary, logging |
| `checks.py` | schema and data-quality checks |
| `test_elt.py`, `test_checks.py` | pytest tests |
| `sales.csv` | small sample input |

## Tech

Python, pandas, SQLite, pytest, logging, Git.
