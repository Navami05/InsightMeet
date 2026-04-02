from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
client = OpenAI()

def extract_actions(transcript: str):
    prompt = f"""
Identify all action items from this meeting.

Return them in bullet points, including:
- Task
- Person Responsible
- Deadline (if any)

--- TRANSCRIPT ---
{transcript}
"""
    return ["ACTION_ITEM_PLACEHOLDER"]