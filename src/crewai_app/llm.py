from crewai import LLM

import os

llm = LLM(
    model=os.getenv("MODEL"),
    api_key=os.getenv("OPENAI_API_KEY"),
)

manager_llm = LLM(
    model=os.getenv("MODEL"),
    api_key=os.getenv("OPENAI_API_KEY"),
)