# Architecture

The responsive dashboard calls a FastAPI service. The API validates financial
transactions, calculates cash-flow and budget metrics, and stores transactions
and department budgets in SQLite.

```text
Finance dashboard → FastAPI → Cash-flow rules → SQLite ledger and budgets
```
