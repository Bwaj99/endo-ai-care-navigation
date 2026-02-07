import json
from typing import Dict, Any, List, Optional

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()


def generate_plan(
    profile: Dict[str, Any],
    triage: Dict[str, Any],
    knowledge: List[Dict[str, Any]],
    resources: List[Dict[str, Any]],
    use_mock: bool = False,
) -> Dict[str, Any]:
    """
    Generates a patient-facing plan.
    If use_mock=True, returns a deterministic mock plan so you can test guardrails without API credits.
    """

    if use_mock:
        # Safe, grounded mock output
        return {
            "next_steps": [
                "Track pelvic pain and related symptoms daily for 30 days (pain score, timing, triggers).",
                "Gather prior medical records, medication history, and any prior imaging results.",
                "Schedule a consultation to discuss symptoms and treatment options, including surgical approaches."
            ],
            "education": [
                "Endometriosis can cause chronic pelvic pain and other symptoms.",
                "Excision removes lesions at the root, while ablation burns surface tissue; many specialists consider excision the gold standard.",
                "Preparing for an appointment often includes symptom tracking and listing treatments tried."
            ],
            "resources": ["res_001", "res_002"]
        }

    prompt = f"""
You are a care-navigation assistant.

Rules:
- Do NOT diagnose.
- Do NOT mention anything not explicitly provided.
- Use ONLY the provided knowledge and resources.
- Output MUST be valid JSON. No extra text.

TRIAGE:
{json.dumps(triage, indent=2)}

KNOWLEDGE:
{json.dumps(knowledge, indent=2)}

RESOURCES:
{json.dumps(resources, indent=2)}

Create a patient-facing plan with:
- "next_steps": list of clear actions (3-6 items)
- "education": key takeaways (1-5 items), grounded in KNOWLEDGE only
- "resources": list of resource IDs used (must match RESOURCES list)
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    raw = response.choices[0].message.content
    return json.loads(raw)
