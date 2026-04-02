from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
client = OpenAI()

def summarize_meeting(transcript: str):
    """
    Generates a concise meeting summary.

    NOTE: API call is incomplete (last 25%).
    """

    prompt = f"""
Summarize the following meeting in 5–7 bullet points.
Focus on key decisions, action points, and outcomes.

--- TRANSCRIPT ---
{transcript}
"""
    return "SUMMARY_PLACEHOLDER"