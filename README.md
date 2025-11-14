# Simple E-Commerce Analysis (SQLite)

This project contains synthetic e-commerce data and a Python script that loads all CSV files into an SQLite database.

## Contents
- data/ → All CSV files
- scripts/ → Python ingestion script
- queries/ → Useful SQL analytics queries

## How to Run

### 1. Install pandas
```
pip install pandas
```

### 2. Run ingestion
```
python scripts/ingest_to_sqlite.py
```

### 3. Use SQLite
```
sqlite3 ecommerce.db
.read queries/customer_summary.sql
```

## Output
- Automatically creates `ecommerce.db`
- Recalculates order totals
- Ready for analytics or BI usage
