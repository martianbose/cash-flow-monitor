from datetime import date,datetime,timedelta,timezone
from .database import FinanceRepository
from .models import Budget,Transaction


def seed_demo(store:FinanceRepository)->int:
    if store.transactions():return 0
    for item in (Budget("Operations",18000),Budget("Marketing",12000),Budget("Technology",16000),Budget("People",14000)):store.add_budget(item)
    today=date.today();now=datetime.now(timezone.utc)
    rows=(
      ("TX-3001","income","Sales","Revenue","Northstar Logistics","Platform subscription",42000,"Bank transfer",True,0),
      ("TX-3002","income","Consulting","Revenue","Aperture Health","Implementation services",18500,"Bank transfer",False,2),
      ("TX-3003","expense","Payroll","People","Payroll","Monthly payroll",11200,"Bank transfer",True,1),
      ("TX-3004","expense","Software","Technology","Cloud Systems","Cloud infrastructure",9800,"Card",True,3),
      ("TX-3005","expense","Advertising","Marketing","Media Network","Campaign spend",10350,"Card",False,4),
      ("TX-3006","expense","Logistics","Operations","Transit Co","Delivery services",7600,"Bank transfer",True,5),
      ("TX-3007","expense","Office","Operations","Workspace Ltd","Office lease",5200,"Bank transfer",True,6),
      ("TX-3008","expense","Software","Technology","SaaS Tools","Team subscriptions",4100,"Card",True,7),
    )
    for ident,kind,category,department,vendor,description,amount,method,recurring,days in rows:store.add_transaction(Transaction(ident,today-timedelta(days=days),kind,category,department,vendor,description,amount,method,recurring,now-timedelta(days=days)))
    return len(rows)
