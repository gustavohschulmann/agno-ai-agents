from fastapi import APIRouter, Depends
from app.api.v1.schemas import Body, ResponseModel
from app.agents.example_agent import get_agent_response

router = APIRouter()

@router.post("/run", response_model=ResponseModel)
async def run_endpoint(body: Body):
    resp = await get_agent_response(body.message)
    return { "response": resp }

