# Anti-Tells, Cut-the-Fluff & Human Rewrites

Rules compiled from an error analysis of 150+ labeled model-written outbound messages, compared against 111 human-written outbound and workplace emails.

---

## 1. What Separates Real Humans From AI Outbound (Measured)

| Signal | Real Human Corpus (`n=111`) | Model AI-Fails (`n=95`) | Rule for Drafting |
|---|---:|---:|---|
| Median message words | **33.0w** | 58.0w | Say the point in half the words |
| Median words per sentence | **10.0w** | 12.0w | One idea per sentence; mix 4w + 14w |
| Median paragraph blocks | **2.0** | 1.0 | Break emails >= 40w into 1–2 sentence blocks |
| Consecutive `Saw... Noticed...` starts | **0.0%** | High | Vary sentence openings every time |

---

## 2. Hard Mechanical & Lexical Bans (Code-Check Grade)

1. **Dashes:** Zero em dashes (`—`) and zero en dashes (`–`). Use commas, periods, colons, or parentheses.
2. **Formatting:** Zero markdown headers, bold buzzwords (`**key takeaway:**`), or bulleted brochure lists in first touches or DMs. No placeholders (`[Name]`, `[Company]`, `[Your name]`), no multi-option blocks (`Option 1/2`, `Turn 1/2`, `A:/B:`, `---`, `Voice note (~20s):`).
3. **Subject Lines (Cold Email):** 1–4 lowercase words, internal-note feel (`website traffic`, `no pricing page?`). Never title-case marketing slogans, `"Re:"` fake threads, `!`, emojis, or `%`/`$` clickbait.
4. **Banned AI Vocabulary:**
   `leverage`, `utilize`, `streamline`, `comprehensive`, `robust`, `innovative`, `cutting-edge`, `game-changing`, `seamless`, `seamlessly`, `empower`, `delve`, `resonate`, `elevate`, `unlock`, `tapestry`, `landscape`, `foster`, `pivotal`, `testament`, `cornerstone`, `intricate`, `beacon`, `synergy`, `holistic`, `transformative`, `unprecedented`, `actionable insights`, `future-proof`, `excited to`, `thrilled to`, `deep dive`, `moving forward`, `spearhead`, `reimagine`, `supercharge`.
5. **Anti-Pitch Disclaimers (Banned):**
   *"No deck, no demo"*, *"No deck, no pitch"*, *"No pitch, just curious"*, *"No pitch, just a look"*, *"No fluff"*, *"No commitment"*, *"No pressure"* (*"no pressure either way"* / *", no pressure"*), *"I'm not pitching"*, *"I'll skip the pitch"*. *(Paradox: saying you aren't pitching screams pitch.)*
6. **Dead Openers & Hollow Closers:**
   - *"I hope this email finds you well"* / *"Hope you're well"* / *"productive week"* / *"I wanted to reach out"* / *"I was on your LinkedIn and noticed"* / *"My name is X and I'm the Y at Z"* / *"In today's fast-paced..."*
   - *"Let me know if this resonates!"* / *"Looking forward to hearing your thoughts!"* / *"Just circling back"* / *"Bumping this to the top of your inbox"* / trailing `"Thanks"` after a `?` CTA.
7. **Robotic Sales Crutches & AI Formulas (Caught in Model Drafts):**
   - Bridges & formulas: *"Fair point, and..."*, *"Fair enough on [Q3/topic]"*, *"Fair call"*, *"Respecting the [quarter] call"*, *"stuck with me"*, *"stood out. Would love to connect."*, *"where the pitch stuck"*, *"That gap is usually where..."*, *"The pattern we see with..."*, *"The [domain] pain we hear from..."*, *"is a rough spot to be in"*, *"You asked for the X-side angle, so here it is."*, *"Since you're juggling a lot, I kept it short."*, *"For what it's worth..."*.
   - Opener/filler crutches: *"quick one"*, *"quick voice note"*, *"which tracks"* / *"that tracks"*, *", right inside Slack"* (or any `, right inside <Tool>` tag-on), *"is a lot"* / *"a lot to hold at once"*, *"would land for you"*.
   - AI stamps & assumption filler:
     - Repetitive consecutive `Saw... Noticed...` sentences
     - Empty company opener: *"Saw [Company] is an enterprise SaaS/software company running..."*
     - Cookie-cutter stamp: *"Saw <X>. <Seller> helps teams <feature>, so <outcome>. Worth comparing notes?"*
     - Team/org assumption filler: *"[Colleague] is an adjacent evaluator"*, *"useful lens"*, *"fit feels close"*, *"fits your motion"*, *"Platform teams juggle velocity..."*
     - Verbatim objection echo: `Fair enough, "Not a priority..."`
     - Capability slogan openers: *"We build metering and billing infrastructure..."* or *"Three weeks in and already owning X, I noticed..."*
8. **Rude, Pushy, Cheesy, or Weak CTAs:**
   - Never ask *"Can I ask where you fall?"*, *"Should we get this going?"*, *"Just kidding"*, or end a question with `"!"` instead of `"?"`.
   - Never ask direct-pain interrogations (*"Are access reviews a pain right now?"*, *"Is that where it hurts most?"*, *"What's holding you back most?"*) or stacked double CTAs (*"Happy to share X. Can I ask one quick question first?"*).
   - **Use peer radar questions instead:** *"Is improving X on your radar?"*, *"How are you handling X today?"*, *"Worth a quick look?"*, *"Open to seeing how they're doing it?"*.

---

## 3. Syntactic Geometry Tells (Kill the AI Sentence Shape)

1. **Negative parallelism / false dichotomy:** *"It's not X, it's Y"*, *"Not just A, B"*, *"Less X, more Y"*, *"X, not Z"*, *"Far from being X..."* -> **Fix:** State affirmatively what it IS.
2. **Negation stacks:** Two consecutive negated fragments (*"Not a data problem. Not a copy problem."*) -> **Fix:** One plain affirmative sentence.
3. **Rule-of-three rhetorical triads:** Three stacked adjectives/clauses (*"faster, smarter, leaner"*) -> **Fix:** Pick the single strongest fact.
4. **Trailing `-ing` participial riders:** *"...ensuring reps sell more, thereby freeing bandwidth"* -> **Fix:** Split into two crisp sentences or use `"so"` + a finite verb.
5. **Pseudo-Q&A & dramatic fragments:** *"The result? ..."*, *"The catch? ..."*, *"Here's the thing:"*, *"Speed. Scale. Precision."*, *"Simple."* -> **Fix:** Normal spoken flow.
6. **Two-stakeholder seesaws & taglines:** *"Marketing wants X, sales wants Y."* / *"Think of it as X meets Y."* -> **Fix:** Talk to the reader's specific day.
7. **Throat-clearing preambles & passive hedging:** *"As B2B teams navigate..."*, *"It's no secret..."*, *"results can be improved"* -> **Fix:** Delete sentence 1; start with active `"Your team..."` or `"You..."`.
8. **Speaker perspective flip :** When the sender is offering to send a resource, keep `"I can send..."` — never flip to `"send me a short note"` unless genuinely asking the buyer to send input.

---

## 4. "Cut the Fluff" 25-Point Micro-Editing Table

| # | Fluff / AI Phrasing | Crisp Human Version |
| :- | :--- | :--- |
| 1 | `As per` | `per` |
| 2 | `A big boost` | `boost` |
| 3 | `I was on your LinkedIn and noticed` | `Noticed` |
| 4 | `Saw you're a digital editor` | `editor` *(cut `digital`)* |
| 5 | `Many creators we work with` | `creators` |
| 6 | `360-degree view` | `360 view` *(or `"See everything in one place."`)* |
| 7 | `Small tweaks` | `tweaks` |
| 8 | `Top quality reps` | `top reps` |
| 9 | `ACME is able to` | `ACME can` |
| 10 | `The reason why is because` | `because` |
| 11 | `Is this worth exploring?` | `Worth exploring?` |
| 12 | `A lot of` | `many` |
| 13 | `In order to` | `to` |
| 14 | `I'm following up to see how the conversation with Pete went.` | `How'd it go with Pete?` |
| 15 | `At the present time` | `now` |
| 16 | `In the near future` | `soon` |
| 17 | `I wanted to reach out` | *(Cut entirely; start with the point.)* |
| 18 | `Major breakthrough` | *(Cut; never hype.)* |
| 19 | `We're on the cutting edge of X` | *(Cut.)* |
| 20 | `Bleeding edge` | *(Cut.)* |
| 21 | `We're the best` | *(Cut; commission breath.)* |
| 22 | `I'm just following up on the demo we had scheduled for Wednesday at 2 pm. Would you like to reschedule?` | `Deferring the demo?` |
| 23 | `100% payout accuracy` | *(Cut unbelievable 100% absolutes.)* |
| 24 | `Companies like ACME and BETA` | `ACME & BETA` |
| 25 | `60X faster to calculate commissions` | `Calculate commissions in 5 minutes instead of 5 hours.` |

---

## 5. Before -> After Human Rewrites

### Anchor 1 — Spoken Connectors Over Compressed Clause Stacking
- **Before (AI Fail):** `"we sit on the other side of the revenue motion, invoice reconciliation, and failed payment recovery, so it can run alongside Gong rather than replace it"`
- **After (Peer Pass):** `"Actually, we complement Gong. We focus on invoice reconciliation and recovering failed payments, so you don't have to block Gong off."`

### Anchor 2 — Conversational Proof Bridge Over Telegraphic Summary
- **Before (AI Fail):** `"Ingrid, fair enough on Q3, noted. For what it's worth, a 300-person compliance data team cut misrouted inbound signals 41%..."`
- **After (Peer Pass):** `"Ingrid, got it. Just as a reference, we worked with a 300-person compliance team and they managed to cut misrouted inbound signals by 41%, and that helped them book 23% more qualified follow-ups."`

### Cold Email Paragraphing & Opener Variety
- **Before (Fail: dense block + `Saw... Noticed...` + template closer):**
  `"Hi Mateo,\n\nSaw LarkspurAI is expanding platform engineering and security ownership across two product teams. Noticed you’ve been thinking about audit-ready access reviews without the quarterly scramble. At your last company, the same evidence folder kept getting starred at every audit cycle and nobody trusted the timestamps. We help teams collect SOC 2 evidence continuously and keep access reviews current. Worth comparing notes?"`
- **After (Pass: 3 crisp blocks, natural peer cadence):**
  `"Subject: audit-ready access reviews\n\nHi Mateo,\n\nSaw you landed at LarkspurAI a few weeks back and your note about audit-ready access reviews.\n\nSame pain I heard at your last spot: evidence folder, stale lists, timestamps nobody trusted.\n\nWorth a quick look at whether that can stay continuous instead of quarterly scramble?"`

### `"Not Now"` Empathy Without Verbatim Echo
- **Before (Fail):** `'Devon, fair enough, "Not a priority right now, send me something to look at later". No big trigger to chase, so I’ll keep it light. Want me to send a short note on how CanyonCloudAI catches Postgres query regressions in CI?'`
- **After (Pass):** `"Totally fair. No rush. If it helps, I can send a short note on how teams catch Postgres regressions in CI before they ship."`
