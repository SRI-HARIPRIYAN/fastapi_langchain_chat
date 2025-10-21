from fastapi import APIRouter
from ..services.llm_chain import chain
from ..services.agent_service import run_agent
from ..schema.Schemas import ChatRequest,ChatResponse

router = APIRouter(prefix="/chat",tags=["Chat"])

@router.post("/",response_model=ChatResponse)
async def chat_endpoint(req:ChatRequest)->ChatResponse:
    if req.mode == "chat":
        res = chain.invoke({"input":req.message})
        return ChatResponse(mode="chat",message=res)
    elif req.mode == "agent":
        res = run_agent(req.message)
        return ChatResponse(mode="agent",message=res)
    else:
        return ChatResponse(mode="error",message="Invalid mode. Use 'chat' or 'agent' ")