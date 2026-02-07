import json
from pathlib import Path
from typing import Dict, List, Any

# Always resolve paths relative to THIS file, not the current working directory.
BASE_DIR = Path(__file__).resolve().parents[1]  # project root (endo_ai_practice)
DATA_DIR = BASE_DIR / "data"


def load_knowledge() -> List[Dict[str, Any]]:
    path = DATA_DIR / "knowledge" / "knowledge.json"
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def load_resources() -> List[Dict[str, Any]]:
    path = DATA_DIR / "resources" / "resources.json"
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def retrieve_knowledge(profile: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Deterministic retrieval based on symptoms + goals.
    Start simple: rules. (Later you can swap in embeddings.)
    """
    knowledge = load_knowledge()
    picked_ids = set()

    symptoms = profile.get("symptoms", {}) or {}
    goals = profile.get("goals", {}) or {}

    # Always useful basics
    picked_ids.add("kb_endo_001")
    picked_ids.add("kb_endo_003")  # appointment prep

    pain = symptoms.get("pelvic_pain_score", None)
    wants_surgery_info = goals.get("surgery_information", None)

    if wants_surgery_info is True or (isinstance(pain, int) and pain >= 6):
        picked_ids.add("kb_endo_002")

    return [k for k in knowledge if k.get("id") in picked_ids]


def retrieve_resources(profile: Dict[str, Any]) -> List[Dict[str, Any]]:
    resources = load_resources()
    location = profile.get("location", {}) or {}
    state = location.get("state", None)

    results = []
    for r in resources:
        if not r.get("verified", False):
            continue

        allowed_states = r.get("states", [])
        if "ALL" in allowed_states or state in allowed_states or state is None:
            results.append(r)

    return results
