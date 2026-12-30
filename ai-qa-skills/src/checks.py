"""Deterministic checks used by the evals. Each one returns the list of problems found."""
import re


def joined_text(items, *fields):
    return " ".join(str(item[field]) for item in items for field in fields).lower()


def missing_topics(topics, text):
    """Topics whose keywords do not appear anywhere in the text."""
    return [t["topic"] for t in topics if not any(k.lower() in text for k in t["any_of"])]


def mentioned_terms(terms, text):
    """Out-of-scope terms that the output brought in on its own."""
    return [term for term in terms if re.search(rf"\b{re.escape(term.lower())}\b", text)]


def unknown_criteria(referenced, known_ids):
    """Criteria ids the output references but that do not exist in the story."""
    return sorted(set(referenced) - set(known_ids))


def uncovered_criteria(scenarios, known_ids):
    covered = {c for s in scenarios for c in s["covers"]}
    return sorted(set(known_ids) - covered)


def missing_types(scenarios, required_types):
    found = {s["type"] for s in scenarios}
    return sorted(set(required_types) - found)


def duplicate_titles(scenarios):
    seen, duplicates = set(), []
    for s in scenarios:
        title = s["title"].strip().lower()
        if title in seen:
            duplicates.append(s["title"])
        seen.add(title)
    return duplicates


def empty_expected_results(scenarios):
    return [s["id"] for s in scenarios if not s["expected_result"].strip()]
