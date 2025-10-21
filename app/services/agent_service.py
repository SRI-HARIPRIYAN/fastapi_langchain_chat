from langchain.agents import create_agent
from langchain.messages import HumanMessage,AIMessage
from .tools import tools

agent = create_agent(
    model="groq:llama-3.1-8b-instant",
    tools=tools,
    system_prompt="You are a helpfull assistant"
)

def run_agent(message:str):
    messages = [
        AIMessage(content="You are a helpful assistant."),
        HumanMessage(content=message)
    ]

    res = agent.invoke({"messages":messages})
    return res["messages"][-1].content if "messages" in res else str(res)