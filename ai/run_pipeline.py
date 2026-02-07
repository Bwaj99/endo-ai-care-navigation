import json
from pathlib import Path

from ai.triage import build_triage_output
from ai.retrieve import retrieve_knowledge, retrieve_resources
from ai.generate_plan import generate_plan
from ai.generate_summary import generate_clinician_summary
from ai.guards import (
    validate_plan_shape,
    validate_plan_resources,
    validate_no_diagnosis_language,
)

BASE_DIR = Path(__file__).resolve().parents[1]   # endo_ai_practice/
DATA_DIR = BASE_DIR / "data"


def load_profile() -> dict:
    path = DATA_DIR / "profiles" / "extracted_profile.json"
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def main():
    profile = load_profile()

    triage = build_triage_output(profile)
    knowledge = retrieve_knowledge(profile)
    resources = retrieve_resources(profile)

    # Keep mock for now (until API quota is fixed)
    plan = generate_plan(profile, triage, knowledge, resources, use_mock=True)
    summary = generate_clinician_summary(profile, use_mock=True)

    # --- Guardrails ---
    validate_plan_shape(plan)
    validate_plan_resources(plan, resources)
    validate_no_diagnosis_language(summary)

    print("\n=== TRIAGE OUTPUT ===\n")
    print(json.dumps(triage, indent=2))

    print("\n=== PATIENT PLAN (validated) ===\n")
    print(json.dumps(plan, indent=2))

    print("\n=== CLINICIAN SUMMARY (validated) ===\n")
    print(summary)


if __name__ == "__main__":
    main()
