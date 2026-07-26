from datetime import date,datetime,timezone
from cashflow_monitor.database import FinanceRepository
from cashflow_monitor.models import Budget,Transaction


def test_repository_stores_financial_records(tmp_path):
    store=FinanceRepository(tmp_path/"finance.db");store.initialize();store.add_budget(Budget("Operations",1000));now=datetime.now(timezone.utc);store.add_transaction(Transaction("T-1",date.today(),"expense","Office","Operations","Vendor","Supplies",100,"Card",False,now))
    assert store.transactions()[0].amount==100
    assert store.budgets()[0].monthly_limit==1000
