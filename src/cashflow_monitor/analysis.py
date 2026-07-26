from .models import Budget,Transaction


def summarize(transactions:list[Transaction],budgets:list[Budget])->dict[str,object]:
    income=sum(x.amount for x in transactions if x.transaction_type=="income")
    expenses=sum(x.amount for x in transactions if x.transaction_type=="expense")
    spent={b.department:sum(x.amount for x in transactions if x.transaction_type=="expense" and x.department==b.department) for b in budgets}
    budget_rows=[{"department":b.department,"budget":b.monthly_limit,"spent":round(spent[b.department],2),"remaining":round(b.monthly_limit-spent[b.department],2),"usage_percent":round(spent[b.department]/b.monthly_limit*100,1) if b.monthly_limit else 0,"status":"over-budget" if spent[b.department]>b.monthly_limit else "at-risk" if spent[b.department]>=b.monthly_limit*.8 else "healthy"} for b in budgets]
    return {"income":round(income,2),"expenses":round(expenses,2),"net_cash_flow":round(income-expenses,2),"operating_margin":round((income-expenses)/income*100,1) if income else 0,"recurring_expenses":round(sum(x.amount for x in transactions if x.transaction_type=="expense" and x.recurring),2),"budget_alerts":sum(x["status"]!="healthy" for x in budget_rows),"budgets":budget_rows}
