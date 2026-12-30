"""Runs a skill against an eval case, either from a recording or against the model.

EVAL_MODE=recorded (default) reads evals/recordings/<skill>/<case>.json and needs no key.
EVAL_MODE=live calls the Claude API; RECORD=1 also saves the output as the new recording.
"""
import hashlib
import json
import os
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path

from schemas import SCHEMAS

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
CASES_DIR = ROOT / "evals" / "cases"
RECORDINGS_DIR = ROOT / "evals" / "recordings"

DEFAULT_MODEL = "claude-opus-5-6"


class StaleRecording(Exception):
    pass


def load_prompt(skill):
    return (SKILLS_DIR / f"{skill}.md").read_text(encoding="utf-8")


def prompt_sha(skill):
    return hashlib.sha256(load_prompt(skill).encode("utf-8")).hexdigest()[:12]


def list_cases(skill):
    return sorted(p.stem for p in (CASES_DIR / skill).glob("*.json"))


def load_case(skill, name):
    return json.loads((CASES_DIR / skill / f"{name}.json").read_text(encoding="utf-8"))


def call_model(skill, case_input):
    import anthropic

    client = anthropic.Anthropic()
    response = client.beta.messages.create(
        model=os.getenv("EVAL_MODEL", DEFAULT_MODEL),
        max_tokens=16000,
        system=load_prompt(skill),
        messages=[{"role": "user", "content": json.dumps(case_input, indent=2)}],
        output_config={
            "effort": "medium",
            "format": {"type": "json_schema", "schema": SCHEMAS[skill]},
        },
        # if the model declines, the API retries on a fallback model in the same call
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"{skill}: no usable output ({response.stop_reason})")
    text = next(b.text for b in reversed(response.content) if b.type == "text")
    return json.loads(text), response.model


def _recording_path(skill, case_name):
    return RECORDINGS_DIR / skill / f"{case_name}.json"


def _save_recording(skill, case_name, output, model):
    path = _recording_path(skill, case_name)
    path.parent.mkdir(parents=True, exist_ok=True)
    recording = {
        "source": f"live run, {model}",
        "recorded_at": date.today().isoformat(),
        "prompt_sha": prompt_sha(skill),
        "output": output,
    }
    path.write_text(json.dumps(recording, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


@lru_cache(maxsize=None)
def get_output(skill, case_name):
    case = load_case(skill, case_name)

    if os.getenv("EVAL_MODE", "recorded") == "live":
        output, model = call_model(skill, case["input"])
        if os.getenv("RECORD") == "1":
            _save_recording(skill, case_name, output, model)
        return output

    recording = json.loads(_recording_path(skill, case_name).read_text(encoding="utf-8"))
    if recording["prompt_sha"] != prompt_sha(skill):
        raise StaleRecording(
            f"skills/{skill}.md changed after this recording was made. "
            f"Run the evals with EVAL_MODE=live RECORD=1 to check the new prompt."
        )
    return recording["output"]


if __name__ == "__main__":
    # python src/runner.py story-analysis evals/cases/story-analysis/coupon-checkout.json
    skill, case_file = sys.argv[1], Path(sys.argv[2])
    case_input = json.loads(case_file.read_text(encoding="utf-8"))["input"]
    output, _ = call_model(skill, case_input)
    print(json.dumps(output, indent=2, ensure_ascii=False))
