from pydantic import BaseModel,Field
from typing import Literal

class ChatRequest(BaseModel):
    message:str
    mode:Literal["chat","agent"] =Field(default="chat")

class ChatResponse(BaseModel):
    message:str
    mode:str