from datetime import date
from fastapi.testclient import TestClient
from cashflow_monitor.api import app,repository
from cashflow_monitor.database import FinanceRepository
from cashflow_monitor.models import Budget


def client_for(tmp_path):
    store=FinanceRepository(tmp_path/"api.db");store.initialize();store.add_budget(Budget("Operations",1000));app.dependency_overrides[repository]=lambda:store;return TestClient(app)


def test_transaction_workflow(tmp_path):
    with client_for(tmp_path) as client:
        response=client.post("/transactions",json={"occurred_on":date.today().isoformat(),"transaction_type":"expense","category":"Office","department":"Operations","vendor":"Vendor","description":"Supplies","amount":250,"payment_method":"Card","recurring":False})
        assert response.status_code==201
        assert client.get("/summary").json()["expenses"]==250


def test_dashboard_health_and_export(tmp_path):
    with client_for(tmp_path) as client:
        assert client.get("/").status_code==200
        assert client.get("/health").json()=={"status":"ok"}
        assert client.get("/transactions/export.csv").status_code==200


def test_negative_amount_rejected(tmp_path):
    with client_for(tmp_path) as client:
        response=client.post("/transactions",json={"occurred_on":date.today().isoformat(),"transaction_type":"expense","category":"Office","department":"Operations","vendor":"Vendor","description":"Supplies","amount":-1,"payment_method":"Card","recurring":False})
        assert response.status_code==422
