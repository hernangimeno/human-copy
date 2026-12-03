# human-copy

A skill that gets an AI model to write B2B outbound (cold emails, follow-ups, LinkedIn notes, DMs and voice notes) the way a person writes to a peer.

Models give themselves away twice. One message sounds like a machine: the buzzwords, the tidy three-part sentences, the "I hope this finds you well". And fifteen messages sound like one message with the names changed. This skill deals with both.

## What it does

- **Build.** Give it a brief or a messy CRM export and it writes the message, the sequence, or the whole batch.
- **Rewrite.** Give it your own cadence and it keeps your touches, your order, your facts and your merge fields (`{{first_name}}`), and changes only the wording, the rhythm and the layout. Anything it would restructure goes in a short note for you to decide.
- **Rewrite + Build.** It rewrites what you have and adds the touches or accounts you ask for, written to differ from the ones you already had.
- **Audit.** It marks drafts PASS or FAIL against your facts, with a reason and a replacement for each failure.

## How it keeps a batch from repeating

Before writing a batch or a sequence, the model fills in a variety map: one row per message, with a choice on eight axes: the angle, the order of moves, the way it opens, the proof, the ask, the length, the subject line and the greeting. No order of moves, opener or ask may cover more than a third of the batch, and no two rows may match on all three. The account's own facts pick the angle. Rotation picks the rest.

In a sequence, each touch has a job (a new angle, a customer story, something useful to hand over, a question about who owns the topic, a short bump, a close), and no touch repeats the angle, proof or ask of an earlier one.

After writing, `scripts/variety_check.py` blanks the account and contact names and fails the set if two messages share a subject line, their first three words or a closing sentence, if a six-word run appears in three accounts or twice in one, if one shape covers more than a third of a channel's messages, or if an em or en dash turns up. A model with no shell compares subject lines, first three words and last sentences by hand.

## Install

The skill is the folder `skills/human-copy`. Copy it to wherever your agent reads skills from. For Claude Code:

```sh
git clone https://github.com/hernangimeno/human-copy.git
cp -R human-copy/skills/human-copy ~/.claude/skills/
```

For a model with no skills folder, paste `SKILL.md` into the system prompt, and add `references/variety-and-sequences.md` when you ask for sequences or batches.

## Use

```text
Use human-copy. Write a 3-touch sequence (email, LinkedIn DM, email) for each of these 12 accounts: <your account notes>
```

```text
Use human-copy. Here is my cadence. Make it sound human and keep its structure: <your cadence>
```

You bring the facts: the skill only uses the numbers and customer names you give it. You also set how many touches a sequence has and when they go out.

## Check a batch yourself

```sh
python3 skills/human-copy/scripts/variety_check.py my_batch.md
```

The file uses one `## Account | Contact` heading per account and one `### Touch 1 | email_t1` heading per touch. The script uses Python 3 and the standard library only.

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
