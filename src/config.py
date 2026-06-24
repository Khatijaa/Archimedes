"""Configuration and settings for the AI Research Assistant."""

import os
from dotenv import load_dotenv

load_dotenv()

# Model Configuration
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gemini-2.5-flash")

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Vertex AI Configuration
USE_VERTEX_AI = os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "false").lower() == "true"
GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
GOOGLE_CLOUD_LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")

def get_model_config():
    """Returns the appropriate model configuration."""
    if USE_VERTEX_AI:
        return {
            "model": DEFAULT_MODEL,
            "vertexai": True,
            "project": GOOGLE_CLOUD_PROJECT,
            "location": GOOGLE_CLOUD_LOCATION,
        }
    return {
        "model": DEFAULT_MODEL,
        "api_key": GOOGLE_API_KEY,
    }