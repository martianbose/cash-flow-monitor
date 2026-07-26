# Cash Flow Monitor

A portfolio-ready financial operations system for tracking income, expenses,
department budgets, recurring commitments, and operating cash flow.

## Features

- Income and expense transaction ledger
- Vendors, categories, departments, and payment methods
- Net cash flow and operating-margin calculations
- Department budget usage and overspending alerts
- Recurring-expense visibility
- Spending analysis by category
- Search, filtering, and CSV export
- Responsive dashboard and documented REST API

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
cash-flow serve
```

Open http://127.0.0.1:8000 and API documentation at
http://127.0.0.1:8000/docs. Demonstration transactions and budgets are created
on the first start.

The included `render.yaml` creates a public Render service. The free portfolio
configuration uses temporary SQLite storage. Production use should add
PostgreSQL, authentication, accounting controls, backups, and audit logging.
