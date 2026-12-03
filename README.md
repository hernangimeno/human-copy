# human-copy

<img width="100%" alt="The same brief written by Claude Opus 5.5 without the skill and with human-copy" src="https://github.com/user-attachments/assets/2309fcd7-1533-4357-919f-e45709080119" />

Writing copy with AI sucks. It's bad.

Not only will you get sloppy copy, but if you fix it, you'll get the same exact formulas and angles for each one of your thousand accounts in a cadence.

human-copy is a skill that tries to fix this. It gets a model to write outbound (cold emails, follow-ups, LinkedIn notes, DMs, voice notes) the way you'd write to a peer, and to give every account its own message.

## What you can ask it for

**Build.** Hand it a brief or a messy CRM export. It writes the message, the sequence or the whole batch.

**Rewrite.** Hand it your own cadence. Your touches, your order, your facts and your merge fields (`{{first_name}}`) stay where they are. It only changes the wording, the rhythm and the layout. If it thinks something should be restructured, it tells you in a short note and leaves the call to you.

**Rewrite + Build.** It rewrites what you have and adds the touches or accounts you ask for. The new ones come out different from the ones you already had.

**Audit.** Give it drafts and your facts. Each draft gets a PASS or a FAIL, a reason, and a replacement if it failed.

## How it stops repeating itself

Before it writes a batch or a sequence, the model plans it. It fills in a variety map, one row per message, and picks eight things for each row: the angle, the order of moves, how it opens, the proof, the ask, the length, the subject line and the greeting.

Two rules keep the rows apart. No order of moves, opener or ask can cover more than a third of the messages on a channel. And no two rows can match on all three.

The angle comes from the account's own facts. The other seven get rotated across the batch.

Sequences work the same way. Every touch has a job: a new angle, a customer story, something useful to hand over, a question about who owns the topic, a short bump, or a close. A touch can't reuse the angle, proof or ask of one that came before it.

Then it checks its own work. `scripts/variety_check.py` blanks the account and contact names, so a formula with the names swapped still counts as a repeat. It skips the variety map, sign-offs and `Noticed:` notes, so a shared "Best," doesn't trip it. The set fails if:

- two messages share a subject line, their first three words or a closing sentence
- the same six-word run shows up in three accounts, or twice in one
- one shape covers more than a third of a channel's messages
- there's an em or en dash in any message

If the model has no shell, it compares subject lines, first three words and last sentences by hand.

## Install

The skill is the folder `skills/human-copy`. Copy it to wherever your agent reads skills from. For Claude Code:

```sh
git clone https://github.com/hernangimeno/human-copy.git
cp -R human-copy/skills/human-copy ~/.claude/skills/
```

No skills folder? Paste `SKILL.md` into the system prompt and add the three files in `references/`, which it points to.

## Use

```text
Use human-copy. Write a 3-touch sequence (email, LinkedIn DM, email) for each of these 12 accounts: <your account notes>
```

```text
Use human-copy. Here is my cadence. Make it sound human and keep its structure: <your cadence>
```

Two things stay with you. It only uses the numbers and customer names you give it, and it says so when a proof point is missing. And you decide how many touches a sequence has and when they go out.

## Check a batch yourself

```sh
python3 skills/human-copy/scripts/variety_check.py my_batch.md
```

The file needs one `## Account | Contact` heading per account. For sequences, add one `### Touch 1 | email_t1` heading per touch. The script runs on Python 3 with the standard library, so there's nothing to install.

## What's in the folder

| File | What it holds |
|---|---|
| `SKILL.md` | The steps: pick the job, plan variety, draft, self-audit, output |
| `references/variety-and-sequences.md` | The eight axes, the variety map, the jobs of a touch |
| `references/channels-plays-and-examples.md` | Length and layout per channel, plays, example messages |
| `references/anti-tells-and-edits.md` | Words and sentence shapes that read as AI, with rewrites |
| `scripts/variety_check.py` | The repetition check |

## License

MIT
