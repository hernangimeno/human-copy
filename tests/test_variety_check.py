"""variety_check.py: a formula batch fails, a varied batch passes."""
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures"
_spec = importlib.util.spec_from_file_location(
    "variety_check", ROOT / "skills" / "human-copy" / "scripts" / "variety_check.py"
)
variety_check = importlib.util.module_from_spec(_spec)
sys.modules["variety_check"] = variety_check
_spec.loader.exec_module(variety_check)


def _run(name):
    messages = variety_check.parse((FIXTURES / name).read_text(encoding="utf-8"))
    return messages, *variety_check.check(messages)


def test_formula_batch_fails_on_every_repeat_kind():
    messages, fails, _ = _run("formula_batch.md")
    assert len(messages) == 3
    kinds = {line.split(":")[0].split(" (")[0] for line in fails}
    assert kinds == {"opener repeated", "closing sentence repeated", "phrase repeated", "shape repeated"}


def test_names_are_blanked_so_swapped_names_still_count():
    _, fails, _ = _run("formula_batch.md")
    assert any('"saw acctx is"' in line for line in fails)


def test_varied_batch_of_sequences_passes():
    messages, fails, _ = _run("varied_batch.md")
    assert len(messages) == 6
    assert {m.channel for m in messages} == {"email_t1", "li_dm_opener"}
    assert fails == []


def test_dash_fails():
    messages = variety_check.parse("## Acme | Ana\nHi Ana,\n\nOne thing — quick.\n")
    fails, _ = variety_check.check(messages)
    assert any(line.startswith("dash") for line in fails)
