from __future__ import annotations
from typing import Dict, Any, List, Tuple


def compute_impact_score(profile: Dict[str, Any]) -> Tuple[int, List[str]]:
    """
    Returns (impact_score_0_to_100, reasons)

    This is NOT a medical severity score. It's a functional burden score
    used to tailor guidance and urgency messaging.
    """
    reasons: List[str] = []
    score = 0

    symptoms = profile.get("symptoms", {}) or {}
    impact = profile.get("functional_impact", {}) or {}

    pelvic_pain = symptoms.get("pelvic_pain_score", None)
    missed_days = impact.get("missed_days_per_month", None)
    er_visits = impact.get("er_visits_last_year", None)

    # Pain contribution (0–50)
    if isinstance(pelvic_pain, int):
        score += min(max(pelvic_pain, 0), 10) * 5  # 0..50
        reasons.append(f"Pelvic pain score {pelvic_pain}/10 contributes {min(max(pelvic_pain,0),10)*5} points.")

    # Missed days contribution (0–30)
    if isinstance(missed_days, int):
        add = min(max(missed_days, 0), 10) * 3  # cap at 10 days -> 30
        score += add
        reasons.append(f"Missed {missed_days} days/month contributes {add} points (capped at 10 days).")

    # ER visits contribution (0–20)
    if isinstance(er_visits, int):
        add = min(max(er_visits, 0), 5) * 4  # cap at 5 visits -> 20
        score += add
        reasons.append(f"{er_visits} ER visits last year contributes {add} points (capped at 5).")

    score = max(0, min(score, 100))
    return score, reasons


def triage_urgency(profile: Dict[str, Any]) -> Tuple[str, List[str]]:
    """
    Returns (urgency_level, reasons)
    urgency_level: EMERGENCY | URGENT | ROUTINE
    """
    red = profile.get("red_flags", {}) or {}
    reasons: List[str] = []

    pregnant = red.get("pregnant", None)
    severe_acute_pain = red.get("severe_acute_pain", None)
    fainting = red.get("fainting", None)
    fever = red.get("fever", None)
    heavy_bleeding = (profile.get("symptoms", {}) or {}).get("heavy_bleeding", None)

    # Emergency rules (examples; refine with clinician later)
    if pregnant is True and severe_acute_pain is True:
        return "EMERGENCY", ["Pregnancy with severe acute pain. Seek emergency care now."]

    if fainting is True:
        return "EMERGENCY", ["Fainting reported. Seek urgent/emergency evaluation now."]

    # Urgent rules
    if fever is True and severe_acute_pain is True:
        return "URGENT", ["Fever + severe pain could indicate infection or other urgent issue."]

    if heavy_bleeding is True:
        return "URGENT", ["Heavy bleeding can require prompt medical evaluation."]

    return "ROUTINE", ["No emergency red flags detected from the provided information."]


def build_triage_output(profile: Dict[str, Any]) -> Dict[str, Any]:
    urgency, urgency_reasons = triage_urgency(profile)
    impact_score, impact_reasons = compute_impact_score(profile)

    return {
        "urgency": urgency,
        "urgency_reasons": urgency_reasons,
        "impact_score": impact_score,
        "impact_reasons": impact_reasons,
        "disclaimer": (
            "This tool is for informational and care-navigation support only and is not a diagnosis. "
            "If you feel unsafe or your symptoms are severe, seek urgent medical care."
        ),
    }
