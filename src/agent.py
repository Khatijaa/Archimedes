"""Main agent definition for the AI Research Assistant."""

from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from .tools import fetch_webpage, calculate
from .prompts import RESEARCH_ASSISTANT_PROMPT
from .config import get_model_config


def create_research_agent():
    """
    Creates and returns the AI Research Assistant agent.
    
    This agent can:
    - Search the web using Google Search
    - Fetch and analyze webpage content
    - Perform calculations
    """
    config = get_model_config()
    
    agent = LlmAgent(
        name="ai_research_assistant",
        description="An AI assistant that researches topics, analyzes content, and answers questions.",
        instruction=RESEARCH_ASSISTANT_PROMPT,
        model=config.get("model", "gemini-2.5-flash"),
        tools=[
            google_search,      # Built-in Google Search tool
            fetch_webpage,      # Custom webpage fetcher
            calculate,          # Custom calculator
        ],
    )
    
    return agent


# Create the root agent instance
root_agent = create_research_agent()