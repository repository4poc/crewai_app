
from crewai import Task
from crewai_app.agents import researcher, coder, reviewer

##################
# Researcher Task
##################
research_task = Task(
    description=(   ## What is the task
        "Conduct comprehensive research on the following topic: {topic}.\n\n"
        "Your responsibilities:\n"
        "1. Identify the most important developments and trends.\n"
        "2. Gather accurate and relevant information.\n"
        "3. Prioritize reliable and authoritative sources.\n"
        "4. Identify potential opportunities, challenges, and risks.\n"
        "5. Distinguish verified facts from opinions or speculation.\n\n"
        "Provide findings that can be used by a software engineer "
        "to develop a practical solution."
        "Before completing the task, use the MCP Current Time Tool and"
        "include the returned time"
    ),
    expected_output=( ## What should be expected output
        "A structured research report containing:\n"
        "- Executive summary\n"
        "- Key findings\n"
        "- Relevant technologies and developments\n"
        "- Opportunities and challenges\n"
        "- Reliable source references\n"
        "- Practical recommendations"
        "- Include current time obtained from MCP Current time tool"
    ),
    agent=researcher ## Which agent will do this task
)


##################
# Coding Task
##################
coding_task = Task(
    description=(
        "Using the research findings, analyze the requirements "
        "and develop an appropriate technical solution.\n\n"
        "Your responsibilities:\n"
        "1. Understand the research findings.\n"
        "2. Identify the technical requirements.\n"
        "3. Design a suitable implementation.\n"
        "4. Write clean, modular, and maintainable code.\n"
        "5. Handle errors and important edge cases.\n"
        "6. Follow security and performance best practices."
    ),
    expected_output=(
        "A complete technical implementation containing:\n"
        "- Implementation overview\n"
        "- Architecture or design decisions\n"
        "- Complete source code\n"
        "- Dependencies and setup instructions\n"
        "- Error handling considerations"
    ),
    agent=coder,
    context=[research_task]
)


##################
# Reviewer Task
##################
review_task = Task(
    description=(
        "Critically review the research findings and generated "
        "implementation.\n\n"
        "Your responsibilities:\n"
        "1. Verify the accuracy and consistency of the findings.\n"
        "2. Inspect the code for bugs and logical errors.\n"
        "3. Identify security vulnerabilities.\n"
        "4. Evaluate code quality and maintainability.\n"
        "5. Check whether requirements have been satisfied.\n"
        "6. Recommend specific improvements.\n"
        "7. Provide a corrected implementation if necessary."
    ),
    expected_output=(
        "A comprehensive quality review containing:\n"
        "- Overall assessment\n"
        "- Identified issues\n"
        "- Security and performance observations\n"
        "- Recommended improvements\n"
        "- Corrected code where necessary\n"
        "- Final approval status"
    ),
    agent=reviewer,
    context=[research_task, coding_task]
)
