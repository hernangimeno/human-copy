# Channels, Plays, RAG Triage & Example Messages

---

## 1. Outbound Play Routing (`framework="auto"`)

| Situation / Play | Email Default | LinkedIn Default |
|---|---|---|
| `cold_net_new` (no trigger) | Josh Braun Poke the Bear (neutral status-quo truth + soft radar Q) | Blank connect or 10-second binary check |
| `cold_net_new` / `event_or_content` (strong trigger) | 3-Paragraph (30MPC) or Triple T (Trigger -> Tension -> Trust -> CTA) | T.Q.T.C. or direct post/comment reaction |
| Data pain + concrete asset | Jordan Crawford PVP (deliver micro-insight upfront) | Text-a-Colleague micro-drop |
| C-suite / VP exec | Justin Michael Spear (<50w, acute pain, binary ask) | 15–20s mid-thought Voice Note |
| Strong risk-free / teardown offer | Offer-Led (humble multi-thread + clear low-risk offer) | Multi-turn permission value drop |
| `multi_threading` | Peer note citing colleague without org-chart guessing or snooping | Short DM asking if looping colleague in makes sense |
| `closed_lost_reengage` | Neutral check explicitly naming **what shipped/changed** since last time | Low-pressure 2-line check-in on whether blocker shift changes timing |
| `competitor_displacement` | Switching-trigger hook + concrete workflow contrast ("complement" if co-existing) | Short binary question on known bottleneck |
| `champion_job_change` | Warm 2–3 short blocks anchored on old workflow they knew + soft look | Brief congratulatory DM; zero heavy stat pitch |
| `warm_intent_plg` | Indirect workflow question (never reveal IP/pricing-page tracking) | Curious question about the use case they touched |
| `objection_reply` | Warm empathy first -> optional soft clarifying question or permission pivot | Calm 1–3 line reply; never quote objection verbatim or dump stats right away |

---

## 2. Clay / HubSpot / Gong / RAG Triage Protocol

When the caller pastes messy multi-chunk context:
1. **Pick freshness over staleness:** Choose the 1–2 week old signal (hiring, post, tool change, Gong friction) and ignore the 14-month-old funding round.
2. **Never leak internal metadata:** Ban `closed-lost`, `propensity`, `lead score`, `MQL`/`SQL score`, `tier A/1`, `internal note`, `AE note`, `"checking out our docs and pricing"`, `"spent ~X min on"`, and unrequested mentions of `HubSpot`/`Clay`/`CRM` pulled only from metadata headers.
3. **Never stack multiple triggers:** Pick **ONE** sharp angle and drop the other 3 chunks so the email stays <= 80w and the DM <= 45w.
4. **Audit proof attribution:** Verify whether a percentage/count in the context came from an external customer case study or from the prospect's own metrics before referencing it.

---

## 3. Example Messages (Human-Written, Anonymized)

Use these to calibrate tone, block spacing, and brevity — copy the **cadence and simplicity**, never the specific facts.

### Cold Email Touch 1 (`email_t1`)
**1. Short trigger + peer proof + soft CTA (`cold_net_new`):**
```text
Subject: noticed you’re hiring sdrs

Hi Dana,

Saw Northwind is hiring three SDRs this quarter, that’s a lot of new mailboxes to get sending without torching your domain.

We help teams scaling outbound keep deliverability steady as they add reps, so the new hires actually reach inboxes from week one instead of month three.

Worth a quick look at how you’re set up for it?
```

**2. Website observation + curiosity gap (`cold_net_new`):**
```text
Subject: no pricing page?

Hi Tom,

Went through your site to understand how you sell, couldn't find a pricing page anywhere.

Usually that means pricing lives in a founder's head and every deal gets negotiated from scratch. Fine at 5 customers, brutal at 50: discounts creep, deals stall, and you can't hand selling to anyone else.

I've helped founders package pricing into something repeatable so deals close faster and a rep can quote without asking you. Worth a 15-minute look at how yours could work?
```

**3. Founder-to-founder + concrete track record (`cold_net_new`):**
```text
Subject: congrats on the raise

Hi Eric,

congrats on your 10 million fundraise.

Before starting this company I built a marketplace handling 10K listings per day and am now building an AI tool for marketplace operators.

Would love to see if it helps your team.
```

**4. Offer-led / risk-reversal cold email (anonymized):**
```text
Subject: quick BrightCart question

Liam! Wasn't quite sure if I should reach out to you or someone else at BrightCart, but I noticed you weren't testing any Meta ads and figured it'd be worth reaching out.

This past year I've worked with 22 B2B SaaS companies (a lot like BrightCart) pairing AI with human creators to make winning ads at half the time and cost.

We've now run this playbook enough times to make it risk-free, and with a fresh year ahead, I'd love to set up BrightCart with a money-back pilot month. If our January ads don't convert, we'll send every dollar back.

Would it make sense to send over more details?
```

### Email Follow-Ups & Objection Replies (`email_followup`)
**5. Warm breakup (`cold_net_new`):**
```text
Subject: closing the loop

Hi Tom, I’ll stop here so I’m not cluttering your inbox.

If fixing the founder-led sales bottleneck ever moves up your list, my door’s open and the pricing-package checklist is yours whenever you want it.

Good luck either way.
```

**6. Multi-threading thread bump (`multi_threading`):**
```text
Subject: quick follow-up

Sent you a note last week on capturing pipeline from organic. Did it land in the right place, or should I send it to someone else on the team?
```

**7. Ultra-short pulse check (`cold_net_new`):**
```text
Totally fine if now isn’t the right time. Did I miss the mark?
```

**8. Warm `"already using a tool"` objection reply (`objection_reply`):**
```text
Makes sense. We often hear that from teams with a tool in place, especially when the bottleneck is getting reps from a blank page to a usable first draft.

Is the current setup working well for prospect-specific messaging, or is that still mostly manual?
```

**9. Warm `"no budget / no priority"` objection reply (`objection_reply`):**
```text
Fair enough. I do not want to force a conversation that has no path.

Is the constraint that there is no software budget this cycle, or that the use case has not earned a budget yet?
```

### LinkedIn Connect, DM Openers & Multi-Turn (`li_connect`, `li_dm_*`)
**10. Connect note (`li_connect`, `event_or_content`):**
```text
Hi Rachel, your post on referral dependence was useful. How are you balancing referral work and new outreach as the team grows? Would love to connect.
```

**11. Connect note (`li_connect`, `cold_net_new`):**
```text
Hi Alex, I help agency owners keep proposal work from crowding out qualified pipeline. Worth connecting?
```

**12. LinkedIn DM opening an information gap (`li_dm_opener`):**
```text
Josh, been working with a few creators to reach salespeople who aren't seeing their posts on LinkedIn. It's been boosting course sales. Open to learning how they're doing it?
```

**13. Closed-lost / territory change DM (`li_dm_opener`, `closed_lost_reengage`):**
```text
Hey Marc, quick note.

When we spoke earlier this year, you mentioned revisiting this around Q2 once budgets reset.

Curious if this is something you're actively looking at now, or if timing has shifted again?
```
