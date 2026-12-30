"""Checks CLAUDE.md against the repo it describes (issue SILKCorp/silkcafe#1)."""
import datetime
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
CLAUDE = ROOT / "CLAUDE.md"


def lines():
    return CLAUDE.read_text(encoding="utf-8").splitlines()


def test_claude_md_exists():
    assert CLAUDE.is_file(), "CLAUDE.md must exist at the repo root"


def test_no_agents_md():
    assert not (ROOT / "AGENTS.md").exists(), "do not create AGENTS.md"


def test_title_and_verified_line():
    text = lines()
    assert text[0].startswith("# "), "first line is the title"
    stamps = [re.fullmatch(r"_Last verified: (\d{4}-\d{2}-\d{2})\._", line) for line in text[:5]]
    dates = [match.group(1) for match in stamps if match]
    assert len(dates) == 1, "one 'Last verified' line near the top"
    datetime.date.fromisoformat(dates[0])  # raises on an impossible date


def test_length_at_most_40_lines():
    assert len(lines()) <= 40


def test_points_to_fleet_standards_and_ownership():
    body = CLAUDE.read_text(encoding="utf-8")
    assert "~/.claude/CLAUDE.md" in body
    assert "hypervoid/hyperharness" in body
    assert "src/hyperharness/prompts/ownership.md" in body


def test_unit_is_reserve():
    assert re.search(r"reserve", CLAUDE.read_text(encoding="utf-8"), re.I)


def test_states_actual_ci_state():
    # The repo has no .gitlab-ci.yml; the file must say so, not invent a pipeline.
    if not (ROOT / ".gitlab-ci.yml").exists():
        assert "no ci" in CLAUDE.read_text(encoding="utf-8").lower()


def test_no_secret_looking_strings():
    body = CLAUDE.read_text(encoding="utf-8")
    assert not re.search(r"(password|token|secret)\s*[:=]\s*\S+", body, re.I)
