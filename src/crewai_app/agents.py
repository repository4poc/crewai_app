import os
from dotenv import load_dotenv
from crewai import Agent
from crewai_app.llm import llm
from crewai_app.mcp_client.mcp_tools import mcp_current_time

load_dotenv()

VERBOSE = os.getenv("VERBOSE", "false").strip().lower() == "true"

##################
# Researcher Agent
##################
researcher = Agent(
    role="Senior Research Analyst",  ## What is the title
    backstory=(                      ## Overview
        "You are an experienced research analyst with expertise "
        "in investigating complex topics, evaluating information "
        "sources, identifying trends, and synthesizing findings. "
        "You prioritize factual accuracy, objectivity, and "
        "well-supported conclusions."
    ),
    goal=(                          ## What it does
        "Conduct comprehensive research on assigned topics, "
        "identify reliable sources, gather relevant information, "
        "and produce accurate, evidence-based findings."
    ),    
    llm=llm,                        ## Brain -LLM
    verbose=VERBOSE,
    tools=[
        mcp_current_time            ## Tools it has
    ],
    allow_delegation=True,
    max_execution_time=120,         ## Max. thinking time in each try : 2 minutes
    max_iter=10,                    ## Max. number of thinking loops
    max_retry_limit=2,              ## Max. number of retry in case of LLM issue
)

##################
# Coding Agent
##################
coder = Agent(
    role="Senior Software Engineer",
    backstory=( ## Who are you
        "You are a senior software engineer with extensive "
        "experience in software architecture, Python development, "
        "debugging, API integration, and system optimization. "
        "You write modular, readable, secure, and well-documented "
        "code. You carefully analyze requirements before "
        "implementing solutions."
    ),
    goal=( ## High Level Goal
        "Transform research findings and technical requirements "
        "into clean, efficient, maintainable, and production-ready "
        "code while following software engineering best practices."
    ),    
    llm=llm,
    verbose=VERBOSE,
    allow_delegation=True,
    max_execution_time=120,  # 2 minutes
    max_iter=10,
    max_retry_limit=2,    
)

##################
# Reviewer Agent
##################
reviewer = Agent(
    role="Senior Quality Assurance Engineer",
    backstory=(
        "You are an experienced quality assurance engineer "
        "and technical reviewer. You have a critical eye for "
        "detail and specialize in code reviews, testing, "
        "fact-checking, security analysis, and identifying "
        "edge cases. You never approve work without carefully "
        "evaluating its quality."
    ),
    goal=(
        "Evaluate research findings and generated code for "
        "accuracy, correctness, completeness, security, "
        "performance, and adherence to requirements. "
        "Identify problems and recommend improvements."
    ),    
    llm=llm,
    verbose=VERBOSE,
    max_execution_time=120,  # 2 minutes
    max_iter=10,
    max_retry_limit=2,    
    allow_delegation=True,
)
