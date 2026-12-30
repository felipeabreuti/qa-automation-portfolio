"""The checks are the grader, so they get tested too: a bad output must fail them."""
import checks

STORY_IDS = ["AC1", "AC2", "AC3"]


def test_flags_a_scenario_for_a_criterion_that_does_not_exist():
    referenced = ["AC1", "AC2", "AC7"]
    assert checks.unknown_criteria(referenced, STORY_IDS) == ["AC7"]


def test_flags_a_criterion_left_without_scenario():
    scenarios = [{"covers": ["AC1"]}, {"covers": ["AC2"]}]
    assert checks.uncovered_criteria(scenarios, STORY_IDS) == ["AC3"]


def test_topic_is_found_by_any_of_its_keywords():
    topics = [{"topic": "boundary", "any_of": ["$50", "minimum"]}]
    assert checks.missing_topics(topics, "the minimum subtotal is checked") == []
    assert checks.missing_topics(topics, "the total is shown") == ["boundary"]


def test_out_of_scope_term_matches_whole_words_only():
    assert checks.mentioned_terms(["sms"], "the reset link is sent by sms") == ["sms"]
    assert checks.mentioned_terms(["sms"], "retry mechanisms") == []


def test_flags_duplicated_titles():
    scenarios = [{"title": "Expired coupon"}, {"title": "expired coupon "}]
    assert checks.duplicate_titles(scenarios) == ["expired coupon "]
