from langchain.tools import tool

@tool("Calculator",return_direct=True)
def calculate(exp:str)->str:
    """Usefull for solving math problems"""

    try:
        return str(eval(exp))
    except Exception as e:
        return f"Error: {str(e)}"
    
tools =[calculate]