from pydantic import BaseModel
from typing import List, Dict


class Goal(BaseModel):
    goal: str
    target_amount: int
    years: int


class CustomerProfile(BaseModel):
    customer_id: str
    age: int
    income: int
    employment: str
    risk_appetite: str


class QueryRequest(BaseModel):
    question: str
    customer_profile: CustomerProfile
    goals: List[Goal]
    existing_investments: Dict[str, int]
    liabilities: Dict[str, int]
    monthly_expenses: int
    credit_score: int



    