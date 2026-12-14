# topic-tutor

An AI agent skill for tutoring a learner on any topic. It calibrates to the learner's education level and available step budget, then teaches through questioning, short explanations, worked examples, practice, and feedback—producing simple study artifacts when helpful.

## Structure

- `SKILL.md` — Core tutoring loop, calibration, mode selection, rules, and self-check.
- `references/calibration.md` — Five education-level profiles (young child through expert) and adjustment rules.
- `references/step-budget.md` — Mode scripts for Snapshot (1 turn), Standard (3–6 turns), and Deep/Mastery (multi-session).
- `references/questioning.md` — Socratic moves, Bloom's taxonomy ladder, misconception probes, and check-question design.
- `references/teaching.md` — Chunking, analogies with limits, worked-to-faded examples, dual coding, Feynman teach-back, and retrieval practice.
- `references/feedback.md` — Response patterns, 5-rung hint ladder, and error analysis.
- `references/subjects.md` — Playbooks for math, sciences, programming, languages, humanities, writing, business, practical skills, and test prep.
- `references/artifacts.md` — Templates for summaries, cheat sheets, Mermaid concept maps, flashcards, quizzes, and study plans.
- `resources/session-log-template.md` — Progress tracker for multi-session tutoring.
- `scripts/flashcards_to_csv.py` — Converts `Q: ... | A: ...` markdown flashcards to Anki/Quizlet CSV/TSV.
- `examples/sample-sessions.md` — Sample sessions across levels and modes.

## Installation

Copy or clone this folder into your agent's skills directory (for example, `~/.gemini/config/skills/topic-tutor` or `.agents/skills/topic-tutor` in a project):

```bash
git clone https://github.com/saifoojoestar/topic-tutor.git ~/.gemini/config/skills/topic-tutor
```
