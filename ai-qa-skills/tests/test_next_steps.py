"""Skills with prompt and cases ready, but no recordings or checks yet. See README, next steps."""
import pytest

from runner import list_cases


@pytest.mark.skip(reason="next step: chain the test design output as input and write the checks")
@pytest.mark.parametrize("case_name", list_cases("test-data"))
def test_test_data(case_name):
    ...


@pytest.mark.skip(reason="next step: load source_path into the input and write the checks")
@pytest.mark.parametrize("case_name", list_cases("test-review"))
def test_test_review(case_name):
    ...
