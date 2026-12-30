import pytest

import checks
from runner import get_output, list_cases, load_case

SKILL = "test-design"


@pytest.fixture(params=list_cases(SKILL))
def case(request):
    data = load_case(SKILL, request.param)
    data["scenarios"] = get_output(SKILL, request.param)["scenarios"]
    data["criteria_ids"] = [ac["id"] for ac in data["input"]["acceptance_criteria"]]
    return data


def test_every_criterion_is_covered(case):
    uncovered = checks.uncovered_criteria(case["scenarios"], case["criteria_ids"])
    assert not uncovered, f"criteria without a scenario: {uncovered}"


def test_does_not_invent_criteria(case):
    referenced = [c for s in case["scenarios"] for c in s["covers"]]
    invented = checks.unknown_criteria(referenced, case["criteria_ids"])
    assert not invented, f"scenarios cover criteria that do not exist: {invented}"


def test_has_positive_negative_and_boundary_scenarios(case):
    missing = checks.missing_types(case["scenarios"], case["expected"]["required_types"])
    assert not missing, f"scenario types missing: {missing}"


def test_includes_expected_scenarios(case):
    text = checks.joined_text(case["scenarios"], "title", "steps", "expected_result")
    missing = checks.missing_topics(case["expected"]["must_include"], text)
    assert not missing, f"scenarios not designed: {missing}"


def test_scenarios_are_distinct_and_verifiable(case):
    assert not checks.duplicate_titles(case["scenarios"])
    assert not checks.empty_expected_results(case["scenarios"])
