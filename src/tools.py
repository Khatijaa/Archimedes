"""Custom tools for the AI Research Assistant."""

import requests
from typing import Dict, Any


def fetch_webpage(url: str) -> str:
    """
    Fetches and extracts text content from a webpage.
    
    Args:
        url: The URL of the webpage to fetch.
    
    Returns:
        The text content of the webpage.
    """
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0"
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        # Simple text extraction (in production, use BeautifulSoup)
        text = response.text
        # Remove HTML tags (basic cleaning)
        import re
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Limit content length
        return text[:8000] if len(text) > 8000 else text
        
    except Exception as e:
        return f"Error fetching webpage: {str(e)}"


def calculate(expression: str) -> str:
    """
    Evaluates a mathematical expression safely.
    
    Args:
        expression: A mathematical expression to evaluate (e.g., "2 + 2 * 3").
    
    Returns:
        The result of the calculation.
    """
    try:
        # Safe evaluation using eval with limited globals
        allowed_names = {
            "abs": abs, "round": round, "max": max, "min": min,
            "sum": sum, "pow": pow
        }
        result = eval(expression, {"__builtins__": {}}, allowed_names)
        return str(result)
    except Exception as e:
        return f"Error in calculation: {str(e)}"