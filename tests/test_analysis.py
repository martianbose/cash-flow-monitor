from datetime import date,datetime,timezone
from cashflow_monitor.analysis import summarize
from cashflow_monitor.models import Budget,Transaction


def transaction(kind,amount,department="Operations",recurring=False):
    now=datetime.now(timezone.utc)
    return Transaction("T",date.today(),kind,"General",department,"Vendor","Description",amount,"Card",recurring,now)


def test_summary_calculates_cash_flow_and_budget():
    result=summarize([transaction("income",10000,"Revenue"),transaction("expense",850,"Operations",True)],[Budget("Operations",1000)])
    assert result["net_cash_flow"]==9150
    assert result["operating_margin"]==91.5
    assert result["budgets"][0]["status"]=="at-risk"
