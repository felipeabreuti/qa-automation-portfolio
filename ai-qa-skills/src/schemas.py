"""JSON schemas the model output must follow, one per skill."""


def _obj(properties, required=None):
    return {
        "type": "object",
        "properties": properties,
        "required": required or list(properties),
        "additionalProperties": False,
    }


_string_list = {"type": "array", "items": {"type": "string"}}

STORY_ANALYSIS = _obj({
    "risks": {"type": "array", "items": _obj({
        "description": {"type": "string"},
        "related_criteria": _string_list,
        "severity": {"type": "string", "enum": ["high", "medium", "low"]},
    })},
    "questions": {"type": "array", "items": _obj({
        "question": {"type": "string"},
        "why_it_matters": {"type": "string"},
    })},
})

TEST_DESIGN = _obj({
    "scenarios": {"type": "array", "items": _obj({
        "id": {"type": "string"},
        "title": {"type": "string"},
        "type": {"type": "string", "enum": ["positive", "negative", "boundary"]},
        "covers": _string_list,
        "steps": _string_list,
        "expected_result": {"type": "string"},
    })},
})

TEST_DATA = _obj({
    "datasets": {"type": "array", "items": _obj({
        "scenario_id": {"type": "string"},
        "records": {"type": "array", "items": _obj({
            "field": {"type": "string"},
            "value": {"type": "string"},
        })},
        "notes": {"type": "string"},
    })},
})

TEST_REVIEW = _obj({
    "gaps": _string_list,
    "issues": {"type": "array", "items": _obj({
        "test": {"type": "string"},
        "problem": {"type": "string"},
    })},
    "good_practices": _string_list,
})

SCHEMAS = {
    "story-analysis": STORY_ANALYSIS,
    "test-design": TEST_DESIGN,
    "test-data": TEST_DATA,
    "test-review": TEST_REVIEW,
}
