from fastapi import APIRouter
from src.api.v1.schemas.query_schema import QueryRequest
from src.agents.agent import get_agent

router = APIRouter()

def format_user_input(request: QueryRequest):
    return f"""
You are a financial advisor AI.

User Question:
{request.question}

Customer Profile:
- Age: {request.customer_profile.age}
- Income: {request.customer_profile.income}
- Employment: {request.customer_profile.employment}
- Risk Appetite: {request.customer_profile.risk_appetite}

Goals:
{[f"{g.goal} - {g.target_amount} in {g.years} years" for g in request.goals]}

Existing Investments:
{request.existing_investments}

Liabilities:
{request.liabilities}

Monthly Expenses: {request.monthly_expenses}
Credit Score: {request.credit_score}

Give a personalized recommendation.
"""


@router.post("/query")
def query_endpoint(request: QueryRequest):
    try:
        agent = get_agent()
        user_input = format_user_input(request)

        response = agent.invoke({
            "messages": [
                {"role": "user", "content": user_input}
            ]
        })

        result = response["messages"][-1].content

        return {"result": result}

    except Exception as e:
        return {"error": str(e)}
    
    