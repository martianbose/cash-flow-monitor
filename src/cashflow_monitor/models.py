from dataclasses import dataclass
from datetime import date, datetime


@dataclass(frozen=True,slots=True)
class Transaction:
    transaction_id:str
    occurred_on:date
    transaction_type:str
    category:str
    department:str
    vendor:str
    description:str
    amount:float
    payment_method:str
    recurring:bool
    created_at:datetime


@dataclass(frozen=True,slots=True)
class Budget:
    department:str
    monthly_limit:float
