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


def _check(text):
    messages = variety_check.parse(text)
    return messages, *variety_check.check(messages)


REWRITE_WITH_SIGNOFFS = """
## Airlines | {{first_name}}
### Touch 1 | email_t1
Hi {{first_name}},

Airlines lose revenue to declined payments even when demand is there.

Open to a quick call this week?

Best,
{{sender_first_name}}

### Touch 2 | email_followup
Hi {{first_name}},

One customer cut re-routing to milliseconds.

Worth a look at your setup?

Best,
{{sender_first_name}}

Noticed:
- Touch 1 and Touch 2 both ask for a call.
- Best,
"""


def test_kept_signoffs_are_not_closing_sentences():
    messages, fails, _ = _check(REWRITE_WITH_SIGNOFFS)
    assert len(messages) == 2
    assert fails == []


def test_noticed_note_is_not_part_of_the_last_message():
    messages, _, _ = _check(REWRITE_WITH_SIGNOFFS)
    assert not any("Noticed" in line or "both ask" in line for line in messages[-1].lines)


def test_signoff_lines():
    is_signoff = variety_check.is_signoff
    for line, previous in [
        ("Best,", "Worth a look?"),
        ("Cheers, Sam.", "Worth a look?"),
        ("Muchas gracias,", "¿Te sirve?"),
        ("{{sender.first_name}}", "Best,"),
        ("Sam", "Worth a look?"),
        ("Łukasz", "Best,"),
        ("Ana Ruiz", "Saludos,"),
    ]:
        assert is_signoff(line, previous), line
    for line, previous in [
        ("Good luck either way.", "Hi Ana,"),
        ("Want me to?", "Hi Ana,"),
        ("Happy Holidays", "Hope the launch went well."),
        ("Open Banking", "Subject line idea:"),
        ("noticed your Pix launch", "Hi Ana,"),
        ("Thanks for your time.", "Hi Ana,"),
    ]:
        assert not is_signoff(line, previous), line


def test_two_line_signoff_in_another_language_is_dropped():
    messages = variety_check.parse(
        "## A | Ana\nHola Ana,\n\n¿Cómo cobran hoy?\n\nMuchas gracias,\nLeo\n"
        "## B | Bea\nHola Bea,\n\n¿Quién lleva la cobranza?\n\nMuchas gracias,\nLeo\n"
    )
    fails, _ = variety_check.check(messages)
    assert fails == []


def test_one_line_dm_is_never_emptied():
    messages = variety_check.parse("## A | Ana\nThanks Ana\n")
    assert variety_check.body_without_greeting(messages[0])


def test_noticed_variants_end_the_message():
    for label in ["Noticed:", "**Noticed**:", "- Noticed:", "## Noticed", "Noticed: touch 2 repeats touch 1"]:
        messages = variety_check.parse(f"## A | Ana\nHi Ana,\n\nHow do you route today?\n\n{label}\n- a note\n")
        assert len(messages) == 1, label
        assert not any("note" in line for line in messages[0].lines), label


def test_lowercase_noticed_in_copy_is_kept():
    messages = variety_check.parse("## A | Ana\nHi Ana,\n\nnoticed: your Pix launch went live.\n\nHow is it going?\n")
    assert any("How is it going?" in line for line in messages[0].lines)


def test_segment_heading_words_are_not_blanked():
    message = variety_check.parse("## Logistics ops leaders | {{first_name}}\nHi {{first_name}},\n\nops leaders plan routes.\n")[0]
    assert "ops leaders plan" in variety_check.blank_names(" ".join(message.lines), message)


def test_common_words_in_account_names_are_not_blanked():
    message = variety_check.parse("## Open English | Ana\nHi Ana,\n\nOpen to trading notes? Open English does it.\n")[0]
    blanked = variety_check.blank_names(" ".join(message.lines), message)
    assert "Open to trading" in blanked and "ACCTX does it" in blanked


def test_code_fences_are_ignored():
    messages, fails, _ = _check("```text\n## Acme | Ana\nHi Ana,\n\nHow do you route today?\n```\n")
    assert messages[0].lines[-1].strip() != "```"
    assert fails == []


def test_long_separator_line_does_not_hang():
    import time
    started = time.monotonic()
    variety_check.parse("## A | Ana\nHi Ana,\n\n" + "-" * 5000 + "\n\nHow do you route today?\n")
    assert time.monotonic() - started < 1
