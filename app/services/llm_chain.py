from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2
)

promt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are an expert AI Engineer. Answer the question to the best of your ability."),
        ("user", "{input}")
    ]
)

output_parser = StrOutputParser()

chain = promt | llm | output_parser