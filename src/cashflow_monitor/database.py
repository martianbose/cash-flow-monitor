import sqlite3
from datetime import date,datetime
from pathlib import Path
from .models import Budget,Transaction


class FinanceRepository:
    def __init__(self,database_path:str|Path="cash_flow.db")->None:self.database_path=str(database_path)
    def connect(self)->sqlite3.Connection:
        connection=sqlite3.connect(self.database_path);connection.row_factory=sqlite3.Row;return connection
    def initialize(self)->None:
        with self.connect() as connection:
            connection.executescript("""
            CREATE TABLE IF NOT EXISTS transactions(
              transaction_id TEXT PRIMARY KEY,occurred_on TEXT NOT NULL,
              transaction_type TEXT NOT NULL CHECK(transaction_type IN('income','expense')),
              category TEXT NOT NULL,department TEXT NOT NULL,vendor TEXT NOT NULL,
              description TEXT NOT NULL,amount REAL NOT NULL CHECK(amount>0),
              payment_method TEXT NOT NULL,recurring INTEGER NOT NULL,created_at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS budgets(
              department TEXT PRIMARY KEY,monthly_limit REAL NOT NULL CHECK(monthly_limit>=0));
            CREATE INDEX IF NOT EXISTS transaction_date_type ON transactions(occurred_on,transaction_type);
            """)
    def add_transaction(self,item:Transaction)->None:
        with self.connect() as c:c.execute("INSERT INTO transactions VALUES(?,?,?,?,?,?,?,?,?,?,?)",(item.transaction_id,item.occurred_on.isoformat(),item.transaction_type,item.category,item.department,item.vendor,item.description,item.amount,item.payment_method,int(item.recurring),item.created_at.isoformat()))
    def add_budget(self,item:Budget)->None:
        with self.connect() as c:c.execute("INSERT OR REPLACE INTO budgets VALUES(?,?)",(item.department,item.monthly_limit))
    def transactions(self)->list[Transaction]:
        with self.connect() as c:rows=c.execute("SELECT * FROM transactions ORDER BY occurred_on DESC,created_at DESC").fetchall()
        return [Transaction(r["transaction_id"],date.fromisoformat(r["occurred_on"]),r["transaction_type"],r["category"],r["department"],r["vendor"],r["description"],float(r["amount"]),r["payment_method"],bool(r["recurring"]),datetime.fromisoformat(r["created_at"])) for r in rows]
    def budgets(self)->list[Budget]:
        with self.connect() as c:rows=c.execute("SELECT * FROM budgets ORDER BY department").fetchall()
        return [Budget(r["department"],float(r["monthly_limit"])) for r in rows]
