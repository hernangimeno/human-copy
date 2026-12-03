#!/usr/bin/env python3
"""Repetition check for a human-copy Sequence or Batch.

Input: a text file in the skill's output layout.

    ## <Account> | <Contact first name>
    ### Touch 1 | email_t1          (optional when each account has one message)
    Subject: ...

    <message>

Lines before the first "## " heading (the variety map), a "Noticed:" note
after a message, code fences and a sign-off at the end of a message
("Best,", "Cheers, Sam", "{{sender_first_name}}") are ignored.
Account and contact names are blanked before comparing, so a formula with
the names swapped still counts as a repeat.

Exit code 0 and "PASS" when the set is clean, 1 and "FAIL" otherwise,
2 when the file holds no messages.
"""
from __future__ import annotations

import math
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field

OPENER_WORDS = 3
RUN_WORDS = 6
RUN_ACCOUNTS = 3

TOKEN = re.compile(r"[^\W_]+(?:'[^\W_]+)*", re.UNICODE)
GREETING_WORD = r"(?:hi|hey|hello|dear|hola|buenas|buen d[ií]a|buenos d[ií]as|oi|ol[aá]|bom dia|boa tarde)"
GREETING = re.compile(
    rf"^\s*(?:{GREETING_WORD}\b[^,!.:\n]{{0,40}}?|NAMEX)\s*[,!.:](?:\s+|$)", re.IGNORECASE
)
# "Noticed:" / "**Noticed**:" / "- Noticed:" / "## Noticed", or "Noticed: ..." with a capital N
NOTICED = re.compile(r"^[-*>#\s]*(?:(?i:noticed)[*\s]*:?[*\s]*$|Noticed[*\s]*:)")
SENTENCE_END = re.compile(r"(?<=[.?!])\s+")
VALEDICTION = (
    r"(?i:best|all the best|best wishes|best regards|kind regards|warm regards|warmly|regards|"
    r"sincerely|take care|thanks|thank you|many thanks|cheers|talk soon|speak soon|"
    r"saludos|un saludo|un abrazo|abrazo|abrazos|gracias|muchas gracias|mil gracias|atentamente|"
    r"cordialmente|obrigado|obrigada|muito obrigado|muito obrigada|abra[cç]o|abra[cç]os|atenciosamente)"
)
MERGE_FIELD = r"(?:\{\{?\s*[\w.]+\s*\}?\})"
NAME_WORD = r"(?:[^\W\d_][\w'-]*)"
# "Best," / "Cheers, Sam." / "Muchas gracias,"
CAPITAL_NAME = r"(?:[^\W\d_a-z][\w'-]*)"
SIGNED_BY = rf"(?:{MERGE_FIELD}(?:\s+{MERGE_FIELD})?|{CAPITAL_NAME}(?:\s+{CAPITAL_NAME}){{0,2}})"
VALEDICTION_LINE = re.compile(rf"^\s*{VALEDICTION}\s*[,!.]?\s*(?:{SIGNED_BY}\s*[.!]?)?\s*$")
# "{{sender.first_name}}" anywhere it is the whole line
MERGE_LINE = re.compile(rf"^\s*{MERGE_FIELD}(?:\s+{MERGE_FIELD})?\s*$")
# "Sam" / "Ana Ruiz": a bare name, trusted only after a valediction or as a single word
BARE_NAME_LINE = re.compile(rf"^\s*{NAME_WORD}(?:\s+{NAME_WORD})?\s*$")
SIGNOFF_MAX_LINES = 2
NAME_STOPWORDS = {
    "the", "and", "of", "for", "de", "del", "la", "el", "los", "las", "y", "e", "do", "da",
    "open", "group", "inc", "labs", "co", "company", "global", "digital", "systems",
    "solutions", "hub", "one", "new", "app", "pay", "air", "health", "salud",
    "next", "first", "better", "real", "now", "all", "top", "best", "big", "smart", "bright",
    "prime", "north", "south", "east", "west", "central", "united", "national", "international",
    "american", "latam", "bank", "insurance", "capital", "money", "cloud", "data", "tech",
    "logistics", "foods", "food", "home", "life", "go", "get", "just", "good", "great",
}


@dataclass
class Message:
    account: str
    contact: str
    label: str
    channel: str
    subject: str = ""
    lines: list[str] = field(default_factory=list)

    @property
    def name(self) -> str:
        return f"{self.account} / {self.label}" if self.label else self.account


def parse(text: str) -> list[Message]:
    messages: list[Message] = []
    account = contact = ""
    current: Message | None = None
    for raw in text.replace("’", "'").replace("‘", "'").splitlines():
        line = raw.rstrip()
        if line.lstrip().startswith("```"):
            continue
        if NOTICED.match(line):
            current = None
            continue
        if line.startswith("## "):
            parts = [p.strip() for p in line[3:].split("|")]
            account, contact = parts[0], (parts[1] if len(parts) > 1 else "")
            current = Message(account, contact, "", "all")
            messages.append(current)
        elif line.startswith("### ") and account:
            parts = [p.strip() for p in line[4:].split("|")]
            channel = parts[1] if len(parts) > 1 else "all"
            if current is not None and not current.label and not _has_text(current):
                messages.pop()
            current = Message(account, contact, parts[0], channel)
            messages.append(current)
        elif current is not None:
            if line.lower().startswith("subject:") and not current.subject and not _has_text(current):
                current.subject = line.split(":", 1)[1].strip()
            elif line.startswith("[Note:"):
                continue
            else:
                current.lines.append(line)
    return [m for m in messages if _has_text(m)]


def _has_text(message: Message) -> bool:
    return any(line.strip() for line in message.lines)


def blank_names(text: str, message: Message) -> str:
    """Blank the full names in any case, and single name words only as written.

    Single words skip short and common words, so an account called "Open English"
    does not turn every "open to" into a match.
    """
    for name, mark in ((message.account, "ACCTX"), (message.contact, "NAMEX")):
        name = name.strip()
        if len(name) > 1:
            text = re.sub(rf"(?<!\w){re.escape(name)}(?!\w)", mark, text, flags=re.IGNORECASE)
        for part in sorted(set(name.split()), key=len, reverse=True):
            if part != name and len(part) > 3 and part[:1].isupper() and part.lower() not in NAME_STOPWORDS:
                text = re.sub(rf"(?<!\w){re.escape(part)}(?!\w)", mark, text)
    return text


def tokens(text: str) -> list[str]:
    return [t.lower() for t in TOKEN.findall(text)]


def is_signoff(line: str, previous: str | None) -> bool:
    if "?" in line:
        return False
    if VALEDICTION_LINE.match(line) or MERGE_LINE.match(line):
        return True
    if BARE_NAME_LINE.match(line) and line.strip()[:1].isupper():
        after_valediction = previous is not None and VALEDICTION_LINE.match(previous) is not None
        return after_valediction or len(line.split()) == 1
    return False


def without_signoff(lines: list[str]) -> list[str]:
    """Drop up to two trailing sign-off lines ("Best," / "Sam" / "Cheers, Sam").

    Never drops the last line of text: a one-line DM stays whole.
    """
    kept = [line for line in lines]
    while kept and not kept[-1].strip():
        kept.pop()
    dropped = 0
    while dropped < SIGNOFF_MAX_LINES and len([l for l in kept if l.strip()]) > 1:
        previous = next((l for l in reversed(kept[:-1]) if l.strip()), None)
        if not is_signoff(kept[-1], previous):
            break
        kept.pop()
        dropped += 1
        while kept and not kept[-1].strip():
            kept.pop()
    return kept


def paragraphs(message: Message) -> list[str]:
    blocks, block = [], []
    for line in without_signoff(message.lines):
        if line.strip():
            block.append(line.strip())
        elif block:
            blocks.append(" ".join(block))
            block = []
    if block:
        blocks.append(" ".join(block))
    return blocks


def body_without_greeting(message: Message) -> list[str]:
    blocks = [blank_names(p, message) for p in paragraphs(message)]
    if not blocks:
        return blocks
    first = GREETING.sub("", blocks[0], count=1)
    return ([first] if first.strip() else []) + blocks[1:]


def sentences(block: str) -> list[str]:
    return [s for s in SENTENCE_END.split(block.strip()) if s.strip()]


def check(messages: list[Message]) -> tuple[list[str], list[str]]:
    fails: list[str] = []
    warns: list[str] = []

    subjects = defaultdict(list)
    openers = defaultdict(list)
    closers = defaultdict(list)
    runs = defaultdict(set)
    run_names = defaultdict(list)
    shapes = defaultdict(lambda: defaultdict(list))
    per_channel = defaultdict(int)

    for m in messages:
        raw = "\n".join(m.lines) + m.subject
        if "—" in raw or "–" in raw:
            fails.append(f"dash: {m.name} contains an em or en dash")

        blocks = body_without_greeting(m)
        if not blocks:
            continue
        body_tokens = tokens(" ".join(blocks))

        if m.subject:
            subjects[" ".join(tokens(blank_names(m.subject, m)))].append(m.name)
        openers[" ".join(body_tokens[:OPENER_WORDS])].append(m.name)
        last = sentences(blocks[-1])
        if last:
            closers[" ".join(tokens(last[-1]))].append(m.name)

        seen = set()
        for i in range(len(body_tokens) - RUN_WORDS + 1):
            run = " ".join(body_tokens[i : i + RUN_WORDS])
            if run in seen:
                continue
            seen.add(run)
            runs[run].add(m.account)
            run_names[run].append(m.name)

        shape = (tuple(len(sentences(b)) for b in blocks), blocks[-1].rstrip().endswith("?"))
        shapes[m.channel][shape].append(m.name)
        per_channel[m.channel] += 1

    for label, table in (("subject", subjects), ("opener", openers), ("closing sentence", closers)):
        for value, names in table.items():
            if value and len(names) > 1:
                fails.append(f'{label} repeated: "{value}" in {", ".join(names)}')

    reported: list[set[str]] = []
    for run, accounts in runs.items():
        names = run_names[run]
        same_account_twice = len(names) > len(accounts)
        if len(accounts) < 2 and not same_account_twice:
            continue
        key = set(names)
        if key in reported:
            continue
        reported.append(key)
        line = f'phrase repeated: "{run}" in {", ".join(names)}'
        if len(accounts) >= RUN_ACCOUNTS or same_account_twice:
            fails.append(line)
        else:
            warns.append(line)

    for channel, table in shapes.items():
        total = per_channel[channel]
        if total < 3:
            continue
        limit = math.ceil(total / 3)
        for (counts, ends_q), names in table.items():
            if len(names) > limit:
                end = "ends on a question" if ends_q else "ends on a statement"
                fails.append(
                    f"shape repeated ({channel}): {len(names)} of {total} messages have "
                    f"paragraphs of {list(counts)} sentences and {end} (limit {limit}): "
                    + ", ".join(names)
                )
    return fails, warns


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as handle:
        messages = parse(handle.read())
    if not messages:
        print("No messages found: expected '## <Account> | <Contact>' headings.")
        return 2
    fails, warns = check(messages)
    for line in warns:
        print("WARN  " + line)
    for line in fails:
        print("FAIL  " + line)
    verdict = "FAIL" if fails else "PASS"
    print(f"{verdict}: {len(messages)} messages, {len(fails)} failures, {len(warns)} warnings")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
