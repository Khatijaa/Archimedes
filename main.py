
import os
import sys
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from src.agent import root_agent


def run_research_query(query: str) -> str:
    """
    Runs a research query through the AI Research Assistant.
    
    Args:
        query: The user's research question or topic.
    
    Returns:
        The agent's final response.
    """
    # Setup
    app_name = "ai_research_assistant"
    user_id = "user_001"
    session_id = "session_001"
    
    # Create session service and session
    session_service = InMemorySessionService()
    session = session_service.create_session(
        app_name=app_name,
        user_id=user_id,
        session_id=session_id
    )
    
    # Create runner
    runner = Runner(
        agent=root_agent,
        app_name=app_name,
        session_service=session_service
    )
    
    # Create user message
    content = types.Content(
        role="user",
        parts=[types.Part(text=query)]
    )
    
    # Run the agent
    print(f"Researching: {query}\n")
    print("-" * 50)
    
    final_response = "No response received."
    for event in runner.run(
        user_id=user_id,
        session_id=session_id,
        new_message=content
    ):
        if event.is_final_response():
            final_response = event.content.parts[0].text
    
    print("-" * 50)
    return final_response


def interactive_mode():
    """Runs the assistant in interactive CLI mode."""
    print("AI Research Assistant")
    print("Type 'exit' or 'quit' to stop\n")
    
    while True:
        query = input("You: ").strip()
        if query.lower() in ["exit", "quit", "q"]:
            print("Goodbye!")
            break
        
        if not query:
            continue
        
        response = run_research_query(query)
        print(f"\n🤖 Assistant:\n{response}\n")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Run single query from command line
        query = " ".join(sys.argv[1:])
        response = run_research_query(query)
        print(response)
    else:
        # Interactive mode
        interactive_mode()