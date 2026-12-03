#!/usr/bin/env python3
"""Repetition check for a human-copy Sequence or Batch.

Input: a text file in the skill's output layout.

    ## <Account> | <Contact first name>
    ### Touch 1 | email_t1          (optional when each account has one message)
    Subject: ...

    <message>

Lines before the first "## " heading (the variety map) are ignored.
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
SENTENCE_END = re.compile(r"(?<=[.?!])\s+")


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
    for name, mark in ((message.account, "ACCTX"), (message.contact, "NAMEX")):
        for part in sorted({name, *name.split()}, key=len, reverse=True):
            if len(part) > 1:
                text = re.sub(rf"(?<!\w){re.escape(part)}(?!\w)", mark, text, flags=re.IGNORECASE)
    return text


def tokens(text: str) -> list[str]:
    return [t.lower() for t in TOKEN.findall(text)]


def paragraphs(message: Message) -> list[str]:
    blocks, block = [], []
    for line in message.lines:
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
