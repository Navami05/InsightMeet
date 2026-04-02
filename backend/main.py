# main.py (75% complete)

from summarizer import summarize_meeting
from action_extractor import extract_actions
from qa_engine import answer_question
from utils import clean_text

sample_transcript = """
Hello team, today we discussed UI changes.
John will redesign the dashboard.
Aisha must prepare the client demo slides.
Next review meeting is scheduled for Monday.
"""

def main():
    print("\n=== INSIGHT MEET — 75% VERSION ===\n")

    cleaned = clean_text(sample_transcript)
    print("CLEANED TRANSCRIPT:\n", cleaned, "\n")

    summary = summarize_meeting(sample_transcript)
    print("SUMMARY:\n", summary, "\n")

    actions = extract_actions(sample_transcript)
    print("ACTION ITEMS:\n", actions, "\n")

    question = "Who will prepare the slides?"
    answer = answer_question(sample_transcript, question)
    print("Q&A:\nQ:", question)
    print("A:", answer)

if __name__ == "__main__":
    main()