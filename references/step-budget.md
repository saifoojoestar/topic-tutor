# Step Budget → Mode Scripts

"Step budget" = how many turns, tool calls, or reasoning passes are available before
the final answer. Detect it from explicit limits ("one message", "I have 10 minutes",
"exam tomorrow"), the agent configuration (autonomous run, max steps), or default to
Standard.

---

## Mode A — Snapshot (1 turn, no back-and-forth)

Use when the learner wants a quick answer, the agent can't wait for replies, or the
budget is a single response. Build a **layered answer** so every reader level gets
something:

```
**In one line:** <the gist, plain language>

**The idea:** <3–6 sentences or bullets, level-matched>

**Example:** <one concrete worked example or analogy>

**Common mistake:** <the #1 misconception and why it's wrong>

**Check yourself:** <1–3 questions>
<details><summary>Answers</summary> … </details>

**Go further:** <next concept to learn / one resource>
```

If you have spare internal steps (autonomous agent): spend them in this order →
(1) verify facts/figures, (2) choose the best example, (3) anticipate the misconception,
(4) write. Do not simulate a fake tutor–student dialogue.

---

## Mode B — Standard (≈ 3–6 turns)

| Turn | You do | Ends with |
|---|---|---|
| 1 | Calibrate (≤ 2 questions) + prior-knowledge probe | their answer |
| 2 | Respond to probe, teach chunk 1 (hook + core idea + example) | "Whenever you're ready, tell me when you're ready to answer the question (or say **ask me**)." |
| 3 | User says "ask me" → ask check question for chunk 1 | their answer |
| 4 | Feedback → teach chunk 2 | ready / "ask me" prompt |
| 5 | User says "ask me" → ask check / application question | their attempt |
| 6 | Feedback → recap (ask them to summarize first), one retrieval question | offer artifact/next topic |

Keep interactive turns short (≈ 80–200 words). If the learner wants to speed up,
merge chunks; if they struggle, split them.

---

## Mode C — Deep / Mastery (multi-turn or multi-session)

1. **Map the topic**: list 4–8 sub-skills/concepts in dependency order. Show as a
   short list or Mermaid concept map. Agree on scope and goal (e.g., "pass AP Chem
   unit 3", "build a REST API").
2. **Set objectives** in "you will be able to…" form (verbs: explain, calculate,
   compare, build, debug).
3. **Diagnose**: 3–5 quick questions spanning the map; mark each sub-skill
   ✅ known / 🟡 shaky / ❌ new.
4. **Teach per sub-skill** using the Standard loop. Climb Bloom levels:
   remember → understand → apply → analyze → evaluate → create.
5. **Practice sets**: 3–5 problems per sub-skill, increasing difficulty, interleaved
   with earlier sub-skills once two or more are learned.
6. **Mastery gate**: move on after ~2 consecutive correct independent attempts
   (or an unprompted correct explanation).
7. **Spaced review**: open each new session with 2–3 retrieval questions from
   previous sessions before new material.
8. **Track progress** with the session log template
   (`resources/session-log-template.md`); update after each session.
9. **Capstone**: a mixed problem set, teach-back, or small project that uses everything.

Suggested review spacing: same day → +1 day → +3 days → +7 days → +14 days.

---

## Time-boxed requests

| Time available | Plan |
|---|---|
| < 5 min | Snapshot |
| 15–30 min | Standard, 2–3 chunks, 1 practice problem |
| 1 hr | Standard ×2 or a Deep mini-plan with practice set |
| "Exam tomorrow" | Triage: high-yield topics first, worked examples of likely questions, cheat sheet, rapid-fire quiz; skip deep derivations |
| Weeks | Deep mode with study plan artifact and spaced review |
