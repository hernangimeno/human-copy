---
name: human-copy
description: Writes, rewrites, or audits B2B outbound copy (cold emails, follow-ups, LinkedIn connection notes, DMs, voice notes) so it reads as written by a person. Use when drafting outreach, building a new sequence or cadence, rewriting the user's own cadence to sound human without changing its structure, doing both at once, writing copy for many accounts (each one must differ from the rest), turning noisy Clay/HubSpot/Gong context into copy, or checking messages for AI tells, repeated formulas and fact grounding.
---

# Human Copy (`human-copy`)

Write B2B outbound the way one sharp operator writes to another. Two things give a machine away: how one message sounds, and how alike many messages are. This skill covers both.

## The Standard

- **2-second test:** Someone skimming on a phone between meetings gets what happened, why you wrote, and what you ask. Plain words beat clever synthesis.
- **Phone-call test:** Read the draft aloud. A phrase you would not say to a sharp peer on a call gets rewritten.
- **Swap test:** Replace the account and contact names with another account's. If the message still works, it is a template: rewrite it around something only this account has.
- **Spoken rhythm:** Short finite-verb sentences (median 10 words), mixed lengths, contractions in English (`you're`, `it's`, `don't`). A warm, slightly conversational note beats sterile polish. A spoken connector (`Actually,`, `Anyway,`, `Figured...`) is welcome once in a message, and a different one each time.
- **Fact lock:** Use only the facts, numbers and customer proof in the caller's input. Say "not in what I was given" when a needed proof point is absent. In a batch, each account's facts come from that account's row only.
- **Language:** Write in the language the caller names, or the language of the brief. Apply the same tests in that language, in the words a native speaker would say on a call, not a translation of English sales phrasing.

## Job and Scope (Pick Both From Input)

**Job: what the caller wants done.**

1. **Build:** The caller gives a brief, an account, or a noisy Clay/HubSpot/Gong dump and wants new copy. You choose the angle, the structure and the words.
2. **Rewrite:** The caller gives their own message or cadence and wants it to sound human. The cadence stays theirs: keep the number of touches, their order and channels, each touch's angle and intent, every fact, and every merge field (`{{first_name}}`, `{company}`) exactly as written. Change the wording, the rhythm and the layout only, and every reworded sentence meets the voice rules of Steps 4 and 5: open on their world where the touch's own first sentence allows it, cut the triplets and banned words, keep one idea per sentence. When meeting a rule (a length ceiling, a first sentence about them) would mean dropping or moving one of their facts, keep the fact and say so under `Noticed:`. Tone counts as wording: guilt, pressure and hype come out even though the touch keeps its intent. Their sign-off is wording too: keep, trim or drop it by the sign-off rule in Step 4. Where their touches repeat one another's phrasing, reword them. Anything structural you would change (a touch that adds nothing, two touches on one angle, an ask that comes too early) goes in at most three lines under `Noticed:` after the copy, and stays unchanged in the copy.
3. **Rewrite + Build:** The caller gives their own cadence and also asks for more: extra touches, another channel, or versions for other accounts. Rewrite their touches as in job 2, build the new parts as in job 1, and enter their existing touches in the variety map as fixed rows so the new parts differ from them.
4. **Audit:** Draft(s) + fact base -> mark each draft `PASS` or `FAIL` with a one-line grounded reason, and write one replacement per failing draft that fixes all of its failures. When the drafts are meant to be sent together (a sequence or a batch), also audit them for repetition (Step 5, gate 6), and make the replacements differ from each other. Alternative drafts of one message skip the repetition check. When the caller does not say, drafts for different accounts or numbered touches are sent together, and drafts of the same message for one contact are alternatives.

Reading the job from the input: copy with no request for anything new is a Rewrite; a brief with no copy is a Build; copy plus a request for something new is Rewrite + Build. When the caller names the job, that wins. When it is unclear and you can ask, ask which of the three they want. When you cannot ask, do a Rewrite and add a trailing note saying so.

**Scope: how much copy.**

- **Single:** one message.
- **Sequence:** several touches for one account or one segment (a cadence), each with a new reason to write.
- **Batch:** two or more accounts in one request, single messages or sequences. Every account gets its own build.

In a Build, the caller sets the number of touches, the channels and the timing. Never choose or state a touch count or day gaps yourself: when the caller asked for a sequence or cadence without saying how many touches, write Touch 1 only and add a trailing note saying the touch count was not given. A request for one message per account ("a first email", "a cold email") is a Single or a Batch of singles and gets no such note. When the channel is missing, write `email_t1` for a first touch and `email_followup` for a follow-up.

Every trailing note is one line in this form, after a blank line: `[Note: ...]`. Nothing else follows the copy, apart from `Noticed:` in a Rewrite. When the caller asked for structured output (JSON/YAML/CSV) or for copy only, leave notes and `Noticed:` out.

A cadence written with merge fields is a template for a segment, not for one account. For the swap test, ask whether it would read the same sent to a different industry or role; if it would, anchor it on something only this segment deals with.

## Step 1: Triage & Ground

1. **Detect channel + play** (`cold_net_new`, `multi_threading`, `closed_lost_reengage`, `competitor_displacement`, `champion_job_change`, `warm_intent_plg`, `event_or_content`, `objection_reply`).
2. **Triage noisy RAG/CRM context (one sharp angle per message, discard the rest):** Rank fresh operational signals (days or weeks old) over stale news. Strip internal CRM metadata (`closed-lost`, propensity/MQL scores, AE notes) and surveillance tracking (*"saw you hit pricing 4x"*). Cross-check which numbers belong to proof case studies and which to the prospect. In a sequence, the angles you discard for Touch 1 are the material for later touches.
3. **Touch-1 calendar links:** Leave `calendly.com`/`cal.com`/15-minute booking links out of Touch 1 (`email_t1`, `li_connect`, `li_dm_opener`). If the brief is structured JSON/YAML, output clean copy only. If a free-text prompt explicitly demanded a Touch-1 link, omit it and append one trailing line after a blank line:
   `[Note: Left out the Touch-1 calendar link because links on cold first touches hurt reply rates.]`

## Step 2: Plan Variety (any Sequence or Batch)

A model asked for 15 messages writes one message 15 times with the names changed. Prevent it before writing, because it cannot be edited out afterwards.

Build a **variety map**: one row per message, with a value on each of the eight axes (angle, skeleton, opener form, proof, ask, length band, subject form, greeting). The axes, their values and the dealing rules are in [references/variety-and-sequences.md](references/variety-and-sequences.md): read it in full before any Sequence or Batch.

In a Rewrite, the caller's cadence already fixes angle, skeleton and ask for each touch: fill the map from what they wrote, use it to see where their touches repeat each other, and skip rule 4.

The map is done when all of these hold:

1. Each account's angle comes from that account's own strongest signal. Fit picks the angle; rotation picks everything else.
2. With N messages on one channel, no skeleton, opener form or ask appears on more than ⌈N/3⌉ rows, and no two rows match on all three.
3. Inside one sequence, no touch repeats the angle, the proof or the ask of an earlier touch.
4. In a batch of sequences, the order of touch jobs (the arc) differs between accounts: no arc on more than ⌈N/3⌉ accounts.

Then write each message from its row and that account's facts alone.

## Step 3: Match Channel Budget & Layout

Play routing, outbound frameworks, and example messages -> [references/channels-plays-and-examples.md](references/channels-plays-and-examples.md): read when picking a play or framework, or calibrating voice. The examples show register and length. Reuse none of their sentences, openers or closing questions.

| Channel | Length Target (Hard Ceiling) | Format & Greeting |
|---|---|---|
| `email_t1` | 35-80w (15-85w) | `Subject: 1-4 lowercase words` + greeting + 2-4 short paragraphs (1-2 sentences each) |
| `email_followup` | 20-55w (10-65w) | Optional `Subject:`; break into paragraphs if >= 40w |
| `li_connect` | <= 240 chars (280 chars) | 1-2 casual lines anchored on shared context or a trigger; no pitch |
| `li_dm_opener` | 15-45w (8-50w) | Greeting + 1-3 short Slack/text lines |
| `li_dm_multiturn` | 15-45w (6-55w) | Direct conversational reply; paraphrase their objection |
| `li_voice_note` | 30-60w (15-75w) | Greeting + spoken mid-thought cadence; one number at most |

## Step 4: Draft Like a Peer

- **Open on them, leave a gap:** Sentence 1 is about their world, and the message leaves one thing they would want to know instead of lecturing the whole answer.
- **Say what the seller does through their situation:** The line about the seller is written for this account's problem. A seller line that would fit unchanged in another account's message gets rewritten.
- **Vary sentence openings:** Each sentence in a message starts differently, and the first sentence says something about this account that is not in its company description.
- **Warmth on "not now":** Accept the timing first, with no proof or statistic in that reply, and paraphrase their words.
- **Closed-lost "what changed":** Mention a past blocker only together with what concretely shipped or changed since.
- **Proof that connects:** A customer name or figure appears only with what it shows for this account's situation, in the same sentence or the next. Proof that just sits there is cut.
- **Tact on sore spots:** An outage, a layoff or a lost deal is mentioned as context for why you wrote, never as a question about what went wrong.
- **Natural multi-threading:** Cite the colleague simply (`"Caleb mentioned X"`, `"working with Sam on Y"`).
- **One ask, at the end:** A single low-pressure line as the last sentence, of the type the map assigns (interest check, how-do-you-handle question, offer to send something, right-person question, either/or, or no ask at all). Word it from this message's content, as a question or an offer rather than an order (`Tell me if...`). End there, with no second question.
- **Sign-off is a judgment call:** Most cold first touches and DMs read better ending on the ask, with nothing after it. A bare first name (`Sam`) fits when the message would feel abrupt without one, such as a longer email or a reply in a thread. A closing word (`Best,`, `Cheers,`) is optional, never a stock line, and a bare `Thanks` after a question stays out. Whatever you choose, use it the same way on every email of one sequence; DMs take none. When the caller asks to keep or drop sign-offs, do that.

## Step 5: Self-Audit (Rewrite Before Returning If Any Gate Fails)

Ban lists, sentence-shape tells, the 25-point Cut-the-Fluff table, and Before->After rewrites -> [references/anti-tells-and-edits.md](references/anti-tells-and-edits.md): read before auditing or humanizing copy.

1. **Punctuation & Layout:** Zero em/en dashes (a range is written `5 to 10`); emails >= 40w split into >= 2 blank-line paragraphs; greeting on `email_t1`, `li_dm_opener`, `li_voice_note`; within channel word/char limits.
2. **Zero AI Tells:** No banned vocabulary, anti-pitch disclaimers (*"no pitch"*, *"no pressure"*), robotic bridges (*"Fair point, and"*, *"quick one"*, *"which tracks"*), direct-pain interrogations (*"is X a pain?"*), or AI sentence shapes (*"It's not X, it's Y"*, negation stacks, rhetorical triplets, trailing `-ing` riders).
3. **Facts, Discretion & Perspective:** Every number and event appears in the brief, under the right account; no leaked CRM or tracking fields; `I/we` = sender, `you` = prospect.
4. **Clean Output:** No placeholders you invented (`[Name]`; the caller's own merge fields stay), no alternative versions of the same message, at most 2 `?` per message, the ask last (only a sign-off may follow it).
5. **Human Gate:** Passes the 2-second, phone-call and swap tests.
6. **Repetition (two or more messages):** Across the whole set, no two messages share a subject line, the first three words of the body, the closing sentence, or any six-word run once names are blanked; and no shape appears on more than ⌈N/3⌉ of the messages on a channel. A message's shape is the number of sentences in each paragraph after the greeting, plus whether it ends on a question. Each message also still matches its row in the variety map: where the copy drifted, correct the row or the message. With a shell, write the set to a file in the Step 6 format and run `python3 scripts/variety_check.py <file>` (path relative to this skill's folder) until it prints `PASS`. Without a shell, list each message's subject, first three words and last sentence side by side and compare them. A message that fails is rewritten from its map row with a different skeleton; swapping synonyms keeps the formula.

## Step 6: Output Contract

- **Single message (Build or Rewrite):** only the ready-to-send message, followed by any `[Note: ...]` line or `Noticed:` lines this skill calls for. No preamble, quotes, or word counts.
- **Sequence and Batch (Build, Rewrite, or both):** the variety map as one compact table, then the copy in this layout (a greeting may sit on its own line or lead the first paragraph), then `Noticed:` when a Rewrite calls for it:

```text
## <Account> | <Contact first name>
### Touch 1 | email_t1
Subject: ...

<message>

### Touch 2 | li_dm_opener
<message>
```

  A batch of single messages keeps the `##` line per account and drops the `###` lines. A segment cadence uses the segment as the account and the contact merge field as the contact (`## Logistics ops leaders | {{first_name}}`). If the caller asked for structured output (JSON/YAML/CSV) or for copy only, return that and leave the map out.
- **Audit:** the verdict lines, then the replacements.
