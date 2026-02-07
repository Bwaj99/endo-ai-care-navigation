from __future__ import annotations
from typing import Dict, Any, List, Set


def allowed_resource_ids(resources: List[Dict[str, Any]]) -> Set[str]:
    return {r.get("id") for r in resources if r.get("id")}


def validate_plan_resources(plan: Dict[str, Any], resources: List[Dict[str, Any]]) -> None:
    """
    Enforces: plan["resources"] must be a list of IDs that exist in resources.json.
    """
    allowed = allowed_resource_ids(resources)

    if "resources" not in plan:
        raise ValueError("Plan is missing required key: 'resources'")

    if not isinstance(plan["resources"], list):
        raise ValueError("Plan['resources'] must be a list of resource IDs")

    bad = [rid for rid in plan["resources"] if rid not in allowed]
    if bad:
        raise ValueError(
            f"Plan references unknown/unverified resource IDs: {bad}. "
            f"Allowed IDs: {sorted(list(allowed))}"
        )


def validate_plan_shape(plan: Dict[str, Any]) -> None:
    """
    Enforces minimal structure.
    """
    required = ["next_steps", "education", "resources"]
    for k in required:
        if k not in plan:
            raise ValueError(f"Plan missing required key: '{k}'")

    if not isinstance(plan["next_steps"], list) or len(plan["next_steps"]) == 0:
        raise ValueError("Plan['next_steps'] must be a non-empty list")

    if not isinstance(plan["education"], list):
        raise ValueError("Plan['education'] must be a list")

    if not isinstance(plan["resources"], list):
        raise ValueError("Plan['resources'] must be a list")


def validate_no_diagnosis_language(text: str) -> None:
    """
    Simple safety filter. You can expand this over time.
    """
    banned_phrases = [
        "you have endometriosis",
        "you likely have endometriosis",
        "diagnose",
        "diagnosis",
        "stage 1",
        "stage 2",
        "stage 3",
        "stage 4",
        "confirmed endometriosis",
    ]
    lower = text.lower()
    hits = [p for p in banned_phrases if p in lower]
    if hits:
        raise ValueError(f"Detected disallowed diagnostic language in output: {hits}")
