import os,sqlite3
from contextlib import asynccontextmanager
from datetime import date,datetime,timezone
from pathlib import Path
from uuid import uuid4
from fastapi import Depends,FastAPI,HTTPException
from fastapi.responses import FileResponse,Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel,Field
from .analysis import summarize
from .database import FinanceRepository
from .demo import seed_demo
from .models import Transaction


class TransactionInput(BaseModel):
    occurred_on:date
    transaction_type:str=Field(pattern="^(income|expense)$")
    category:str=Field(min_length=1,max_length=80)
    department:str=Field(min_length=1,max_length=80)
    vendor:str=Field(min_length=1,max_length=120)
    description:str=Field(min_length=2,max_length=180)
    amount:float=Field(gt=0)
    payment_method:str=Field(min_length=1,max_length=60)
    recurring:bool=False


def repository()->FinanceRepository:
    store=FinanceRepository(Path(os.environ.get("CASH_FLOW_DB","cash_flow.db")));store.initialize();return store
def payload(x:Transaction)->dict[str,object]:
    return {"transaction_id":x.transaction_id,"occurred_on":x.occurred_on,"transaction_type":x.transaction_type,"category":x.category,"department":x.department,"vendor":x.vendor,"description":x.description,"amount":x.amount,"payment_method":x.payment_method,"recurring":x.recurring,"created_at":x.created_at}
@asynccontextmanager
async def lifespan(_:FastAPI):
    seed_demo(repository());yield


app=FastAPI(title="Cash Flow Monitor API",version="0.1.0",description="Track business income, expenses, budgets, and cash-flow performance.",lifespan=lifespan)
web=Path(__file__).with_name("web");app.mount("/assets",StaticFiles(directory=web),name="assets")
@app.get("/",response_class=FileResponse)
def dashboard()->FileResponse:return FileResponse(web/"index.html")
@app.get("/health")
def health()->dict[str,str]:return {"status":"ok"}
@app.get("/transactions")
def transactions(store:FinanceRepository=Depends(repository))->dict[str,object]:return {"transactions":[payload(x) for x in store.transactions()]}
@app.get("/summary")
def summary(store:FinanceRepository=Depends(repository))->dict[str,object]:return summarize(store.transactions(),store.budgets())
@app.post("/transactions",status_code=201)
def create_transaction(data:TransactionInput,store:FinanceRepository=Depends(repository))->dict[str,object]:
    item=Transaction(f"TX-{uuid4().hex[:7].upper()}",created_at=datetime.now(timezone.utc),**data.model_dump())
    try:store.add_transaction(item)
    except sqlite3.IntegrityError as error:raise HTTPException(status_code=409,detail="Transaction identifier conflict.") from error
    return payload(item)
@app.get("/transactions/export.csv")
def export(store:FinanceRepository=Depends(repository))->Response:
    rows=["transaction_id,date,type,category,department,vendor,description,amount,payment_method,recurring"]
    for x in store.transactions():
        values=(x.transaction_id,x.occurred_on,x.transaction_type,x.category,x.department,x.vendor,x.description,x.amount,x.payment_method,x.recurring)
        rows.append(",".join(f'"{v}"' if "," in str(v) else str(v) for v in values))
    return Response("\n".join(rows),media_type="text/csv",headers={"Content-Disposition":"attachment; filename=cash-flow.csv"})
