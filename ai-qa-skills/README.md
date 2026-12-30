# ai-qa-skills

A small QA pipeline built on an LLM, where each skill does one step of the work, and a set of evals that check whether each skill does its job.

| Skill | Input | Output | Status |
|---|---|---|---|
| [story-analysis](skills/story-analysis.md) | user story | risks and open questions | prompt, cases, evals |
| [test-design](skills/test-design.md) | user story | test scenarios | prompt, cases, evals |
| [test-data](skills/test-data.md) | story and scenarios | test data per scenario | prompt and case |
| [test-review](skills/test-review.md) | existing test file | gaps, issues, good practices | prompt and case |

All stories in `evals/cases` are fictional (an online bookstore checkout and a password reset).

## What the evals check

The output of every skill is forced into a JSON schema ([schemas.py](src/schemas.py)), so the checks can be plain code instead of another LLM grading the answer.

- **Does it get it right:** each case lists the risks, questions or scenarios that must show up. A topic passes when any of its keywords appears.
- **Does it make things up:** criteria ids referenced by the output must exist in the story, and terms that are out of scope for the story must not appear.
- **Does it get worse when the prompt changes:** every recording stores the hash of the prompt it was made with. If a prompt in `skills/` changes, the recorded evals fail until the new prompt is run against the model and passes the same checks.

The checks themselves are tested in [test_checks.py](tests/test_checks.py), with outputs that must fail.

## Running

Needs Python 3.12.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

By default the evals read `evals/recordings` and need no API key. To run against the model:

```bash
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
EVAL_MODE=live pytest            # calls the model, uses API credits
EVAL_MODE=live RECORD=1 pytest   # same, and saves the outputs as the new recordings
```

`EVAL_MODE=live` calls the Claude API with `claude-opus-5-6` (set `EVAL_MODEL` to use another one). To run a single skill on a case and see the output:

```bash
python src/runner.py story-analysis evals/cases/story-analysis/coupon-checkout.json
```

In GitHub Actions the `ai-skills` job runs on every push with the recordings. A manual run with `ai_eval_mode: live` uses the `ANTHROPIC_API_KEY` secret, when it is set in the repository.

## Notes

- The recordings in this first version are hand-written examples, marked as such in their `source` field. The first `EVAL_MODE=live RECORD=1` run replaces them with real model output.
- The keyword checks are simple on purpose. They catch a missing boundary or an invented criterion, but not a badly written scenario.

## Next steps

- [ ] Run the evals live and commit the real recordings.
- [ ] `test-data`: take the scenarios from `test-design` as input (the case already points to them) and write the checks: boundary values present, only fake data, one dataset per scenario.
- [ ] `test-review`: load `source_path` into the input, run it on [login.spec.ts](../tests-e2e/tests/login.spec.ts) and write the checks for the expected gap and good practice.
- [ ] Chain the four skills in one command, story in and scenarios with data out.
- [ ] Track a score per skill across runs instead of only pass or fail.
