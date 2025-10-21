import os
from dotenv import load_dotenv

load_dotenv()
print("GROQ_API_KEY:", os.getenv("GROQ_API_KEY"))

class Settings:
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY")
    LANG_SMITH_API_KEY: str = os.getenv("LANG_SMITH_API_KEY")
    LANGCHAIN_PROJECT: str = os.getenv("LANGCHAIN_PROJECT", "Agentic2.0")
    LANGCHAIN_TRACING_V2: str = "true"

    def configure_env(self):
        os.environ["GROQ_API_KEY"] = self.GROQ_API_KEY
        os.environ["LANG_SMITH_API_KEY"] = self.LANG_SMITH_API_KEY
        os.environ["LANGCHAIN_PROJECT"] = self.LANGCHAIN_PROJECT
        os.environ["LANGCHAIN_TRACING_V2"] = self.LANGCHAIN_TRACING_V2


settings = Settings()
settings.configure_env()