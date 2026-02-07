import json
from typing import Dict, Any

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


def generate_clinician_summary(profile: Dict[str, Any], use_mock: bool = False) -> str:
    """
    Clinician-facing summary (non-diagnostic).
    If use_mock=True, returns a deterministic summary for testing without API credits.
    """
    if use_mock:
        return (
            "Patient reports chronic cyclical pelvic pain (8/10) with pain during intercourse and bowel-related pain. "
            "Functional impact includes ~3 missed days/month and 1 ER visit in the past year. "
            "No prior surgery, imaging, or medication trials documented. No red flags reported."
        )

    prompt = f"""
Summarize this case for a clinician.

Rules:
- Max 120 words
- No diagnosis
- Objective, neutral tone
- Focus on symptoms, functional impact, and goals

PROFILE:
{json.dumps(profile, indent=2)}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    return response.choices[0].message.content.strip()
