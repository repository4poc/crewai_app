
import gradio as gr
import asyncio
import uuid
import logging
import sys

from pathlib import Path
from dotenv import load_dotenv
from crewai_app.crews import run_crew

load_dotenv()

# --------------------------------------------------
# Project Configuration
# --------------------------------------------------

CURRENT_DIR = Path(__file__).resolve().parent
SRC_DIR = CURRENT_DIR.parent

if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

# --------------------------------------------------
# Logger
# --------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# --------------------------------------------------
# Chat Function
# --------------------------------------------------

async def appInit(message, history, secret_key, thread_id):
    if not message or not message.strip():
        return "Please enter a research topic."
    try:
        result = await asyncio.to_thread(
            run_crew,
            message,
            secret_key
        )
        return str(result)
    except Exception:
        logger.exception("Application error")
        return (
            "An error occurred while processing your request. "
            "Please check the application logs."
        )


# --------------------------------------------------
# Main Application
# --------------------------------------------------
def main():
    demo = gr.ChatInterface(
        fn=appInit,
        additional_inputs=[
            gr.Textbox(
                label="Secret Key",
                placeholder="Enter your secret key",
                type="password"
            ),
            gr.Textbox(
                value=lambda: str(uuid.uuid4()),
                visible=False,
                label="Thread ID"
            )
        ],
        cache_examples=False,
        title="Multi-Agent Research App using CrewAI",
        description=(
            "Research, develop, and review solutions "
            "using a multi-agent AI system. "
            "A valid secret key is required."
        ),
        chatbot=gr.Chatbot(
            show_label=False,
            height=600,
            placeholder="Ask your research question..."
        ),
        textbox=gr.Textbox(
            placeholder="What would you like to research?",
            container=False
        )
    )
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        theme=gr.themes.Base()
    )

if __name__ == "__main__":
    main()
