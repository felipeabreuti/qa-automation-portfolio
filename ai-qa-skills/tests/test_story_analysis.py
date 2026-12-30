import pytest

import checks
from runner import get_output, list_cases, load_case

SKILL = "story-analysis"


@pytest.fixture(params=list_cases(SKILL))
def case(request):
    data = load_case(SKILL, request.param)
    data["output"] = get_output(SKILL, request.param)
    return data


def test_flags_expected_risks(case):
    text = checks.joined_text(case["output"]["risks"], "description")
    missing = checks.missing_topics(case["expected"]["must_flag"], text)
    assert not missing, f"risks not flagged: {missing}"


def test_asks_expected_questions(case):
    text = checks.joined_text(case["output"]["questions"], "question", "why_it_matters")
    missing = checks.missing_topics(case["expected"]["must_ask"], text)
    assert not missing, f"questions not asked: {missing}"


def test_only_references_criteria_from_the_story(case):
    known = [ac["id"] for ac in case["input"]["acceptance_criteria"]]
    referenced = [c for risk in case["output"]["risks"] for c in risk["related_criteria"]]
    invented = checks.unknown_criteria(referenced, known)
    assert not invented, f"criteria that do not exist in the story: {invented}"


def test_does_not_bring_in_features_outside_the_story(case):
    output = case["output"]
    text = checks.joined_text(output["risks"], "description") + " " + \
        checks.joined_text(output["questions"], "question", "why_it_matters")
    found = checks.mentioned_terms(case["expected"]["out_of_scope"], text)
    assert not found, f"out of scope terms in the analysis: {found}"
