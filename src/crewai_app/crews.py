
import os
import secrets
from dotenv import load_dotenv

from crewai import Crew, Process
from crewai_app.llm import manager_llm
from crewai_app.agents import researcher, coder, reviewer
from crewai_app.tasks import research_task, coding_task, review_task

load_dotenv()

VERBOSE = os.getenv(
    "VERBOSE", "false"
).strip().lower() == "true"

SECRET_KEY = os.getenv("SECRET_KEY")

##################
# Crew
##################
agents_crew = Crew(
    agents=[
        researcher,
        coder,
        reviewer
    ],
    tasks=[
        research_task,
        coding_task,
        review_task
    ],
    process=Process.sequential,
    verbose=VERBOSE,
    # manager_llm= manager_llm
)


def run_crew(topic: str, user_secret_key: str = None):
    """
    Authenticate the user before executing the CrewAI workflow.
    """
    # 1. Check if the user provided a key
    if not user_secret_key or not user_secret_key.strip():
        return "Sorry, you need a secret key to use this agent."

    # 2. Check if the server secret key is configured
    if not SECRET_KEY:
        raise RuntimeError(
            "Authentication configuration is missing."
        )

    # 3. Validate the provided key
    if not secrets.compare_digest(
        user_secret_key,
        SECRET_KEY
    ):
        return "Sorry, invalid secret key. Access denied."

    # 4. Validate the research topic
    if not topic or not topic.strip():
        return "Please enter a research topic."

    # 5. Authentication successful: execute CrewAI
    result = agents_crew.kickoff(
        inputs={
            "topic": topic
        }
    )
    return result
