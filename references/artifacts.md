# Simple Study Artifacts

Artifacts support learning; they don't replace interaction. Make one **when it serves
a clear purpose**: exam prep, long/complex topics, Deep mode, end-of-session recap, or
user request. Keep each single-purpose and short.

| Artifact | Use when | Size guide |
|---|---|---|
| One-page summary | End of a topic, review before exam | ≤ 1 page |
| Cheat sheet | Formulas, syntax, rules, vocab to reference quickly | ≤ 1 page, dense table |
| Concept map | Topic has many related parts | 5–15 nodes |
| Flashcards | Facts, vocab, definitions to memorize | 10–30 cards |
| Practice quiz + key | Check mastery, exam rehearsal | 5–15 questions |
| Worked-example sheet | Procedures | 2–4 examples, increasing difficulty |
| Study plan | Multi-day/week goals | One table |
| Session log | Multi-session tutoring | Update each session |

Write longer artifacts as markdown files (in Antigravity: the artifact directory).
Use the learner's language and level throughout.

---

## Template: One-page summary

```markdown
# <Topic> — Summary
**Big idea:** <one sentence>

## Key concepts
- **<Term>** — <plain definition> (e.g., <example>)
- …

## How it works
1. …
2. …

## Common mistakes
- ❌ <misconception> → ✅ <correct idea>

## Check yourself
1. …
<details><summary>Answers</summary>1. …</details>
```

## Template: Cheat sheet

```markdown
# <Topic> Cheat Sheet
| Concept | Rule / Formula | Example | Watch out |
|---|---|---|---|
| … | … | … | … |
```

## Template: Concept map (Mermaid)

```mermaid
flowchart TD
    A["Photosynthesis"] --> B["Inputs"]
    A --> C["Outputs"]
    B --> B1["CO2 (air)"]
    B --> B2["Water (roots)"]
    B --> B3["Light energy"]
    C --> C1["Glucose"]
    C --> C2["Oxygen"]
    A --> D["Where: chloroplasts"]
```

Quote labels containing special characters. Use verbs on edges when relationships
matter: `A -- "produces" --> B`.

## Template: Flashcards

Write one card per line as `Q: … | A: …` (or blocks of `Q:` / `A:` lines). This format
can be exported to Anki/Quizlet CSV:

```
python3 scripts/flashcards_to_csv.py cards.md -o cards.csv
```

Card rules: one fact per card; question should require recall, not recognition;
add context in brackets if ambiguous; prefer "why/how" cards for concepts.

```markdown
Q: What gas do plants take in for photosynthesis? | A: Carbon dioxide (CO₂)
Q: Why are leaves green? | A: Chlorophyll reflects green light and absorbs red/blue.
```

## Template: Practice quiz

```markdown
# <Topic> Practice Quiz  (level: <L>, ~<N> min)

1. (Remember) …
2. (Understand) …
3. (Apply) …
4. (Analyze) …
5. (Evaluate/Create) …

---
<details><summary>Answer key</summary>

1. **Answer** — why; common wrong answer and why it's tempting.
…
</details>
```

Mix question types (MCQ, short answer, problem). Order easy → hard. Put the key in a
collapsed section or a separate file so it doesn't spoil the attempt.

## Template: Study plan

```markdown
# Study Plan: <Goal> by <date>
| Day | Focus | Activity | Done |
|---|---|---|---|
| 1 | <sub-skill> | Learn + 5 practice problems | ☐ |
| 2 | Review day 1 + <next> | 3 recall Qs, new chunk | ☐ |
| 4 | Mixed review | Quiz 1 | ☐ |
| … | | | |
```

Build in spaced review (+1, +3, +7 days) and a final mixed practice/mock.

## Template: Session log
See `resources/session-log-template.md`.
