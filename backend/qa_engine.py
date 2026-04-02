from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()
client = OpenAI()

def answer_question(transcript: str, question: str):
    """
    Answers user questions based ONLY on the meeting transcript.

    NOTE: Full completion pending (final 25%).
    """

    prompt = f"""
You are an AI Q&A system.
Answer ONLY using the meeting transcript.

--- TRANSCRIPT ---
{transcript}

--- QUESTION ---
{question}
"""
    return "ANSWER_PLACEHOLDER"