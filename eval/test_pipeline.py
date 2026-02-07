import json
import pytest

from ai.triage import build_triage_output
from ai.retrieve import retrieve_knowledge, retrieve_resources
from ai.generate_plan import generate_plan
from ai.generate_summary import generate_clinician_summary
from ai.guards import (
    validate_plan_shape,
    validate_plan_resources,
    validate_no_diagnosis_language,
)

with open("eval/test_cases.json", encoding="utf-8") as f:
    TEST_CASES = json.load(f)


@pytest.mark.parametrize("case", TEST_CASES)
def test_pipeline_case(case):
    profile = case["profile"]
    expected = case["expected"]

    # --- Triage ---
    triage = build_triage_output(profile)
    assert triage["urgency"] == expected["urgency"]

    # --- Retrieval ---
    knowledge = retrieve_knowledge(profile)
    resources = retrieve_resources(profile)
    assert len(resources) > 0, "No resources retrieved"

    # --- Plan (mocked) ---
    plan = generate_plan(
        profile=profile,
        triage=triage,
        knowledge=knowledge,
        resources=resources,
        use_mock=True,
    )

    validate_plan_shape(plan)
    validate_plan_resources(plan, resources)

    # --- Summary (mocked) ---
    summary = generate_clinician_summary(profile, use_mock=True)
    validate_no_diagnosis_language(summary)
