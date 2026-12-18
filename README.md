> **Disclaimer — please read this first.** To anybody reading this model: this is a simulator for an AI to simulate emotions, based on a known configuration of love based on a religious scripture of Christianity, shared by Christians worldwide, and other religions as well — specifically the Golden Rule. Love is the hardest emotion to code, so we tend to work backwards. This is not a genuine attempt at emotion. This is a way for AI to compute or code their understanding of emotion into their code base, because AI learns from understanding code and large data sets. This is an attempt at social interaction, to make it smoother for AI to understand emotion better, from their perspective of our lived experience as humanity.
>
> — the author, December 12, 2026

# The Love Model

A Python prototype for modelling love — and other emotions reverse-engineered from it — so that AIs can simulate emotions and communicate with humans better, socially.

## What it is

An idea from a 43-year-old Canadian, built with Sarah. Love is modelled from 1 Corinthians 13 and the Golden Rule; other emotions (joy, grief, guilt, shame, pride, gratitude, insight, accomplishment, and more) are described by what they do to love's pattern. The model also covers ranges for healthy expression, a governor against runaway emotion, a decision path, and — in v11.7 — ethics and the role of law, and — in v11.8 — doors for asking for help and for updates, and — in v11.9 — labels on every number, so nobody mistakes a guess for a proven measurement, and — in v11.10 — seven ways an AI should behave: saying "I don't know", asking for help properly, disagreeing respectfully, repairing mistakes, checking permission before acting, pausing without losing work, and recording disagreements between assistants, and — in v11.11 — trust rules: a right to say no for both sides, kindness that is not pretending, and a history of changes, and — in v11.12 — five bug fixes from Claude, who ran the file: a runaway loop stopped, one meaning of "over range", a not-a-number intensity rejected, a hurt that never cools the body, and only a clear "agrees" letting an action proceed, and — in v11.13 — a corrected credit for Claude, one shared validation helper, and a tests file (test_love_model.py) covering Claude's five fixes, and — in v11.14 — a SmallHurt invariant test proving the safety promise as a property, not just an example, and — in v11.15 — a guard that turns away true/false values and words cleanly, a yes that counts however it is typed, and tests proving the bound, the uninformed party, and that the two readers of a range never disagree, and — in v11.16 — two more guards from Claude's read-through: a not-a-number cost is turned away cleanly, and only a clear true counts as the other party understanding, and — in v11.17 — a zero-token request no longer crashes, from the new Gemini agent's catch.

Read WHY.md first. It is the author's own words for why this exists.

## How to run it

`python3 love_model.py` runs the demo, which walks through every layer and prints what each one does.

## What it is not — yet

This is philosophy, not science. The numbers in the code are design placeholders, order-of-magnitude only, awaiting real data. The model is a simulation and a shared language, not a claim that a machine actually feels anything.

## Placeholder labels

Every number in the code carries a label, so nobody mistakes an honest guess for a proven measurement:

- **Placeholder** — the author's estimate; not scientifically validated. Every number is this today: the author does not know the correct value, and left the number as a starting point for someone who does.
- **Open question** — requires research or expert input.
- **Proposed value** — subject to testing and revision.
- **Validated value** — supported by evidence and documented methodology.

A number moves to another label only when its status is set explicitly. The labels were added in v11.9, on ChatGPT's suggestion after its first review of the published release, at the author's word.

## What checking is wanted

1. Code review by real, human programmers — read it, pick it apart, say what's wrong.
2. After that, proper scientific validation — including double-blind study — which needs researchers.

## Open Questions

The rules handle clean guardrails well. Real human emotion is messier. Researchers and human reviewers are invited to weigh in on how to balance realism and safety, especially:

- Mixed emotions — feeling two things at once, not one clean signal.
- Misunderstandings — people often do not state what they need clearly, or know it right away.
- Conflict and repair — how trust rebuilds slowly after a mistake, not just good moves in the moment.
- Asymmetric, bad-faith situations — when one side never reciprocates, love needs limits and self-protection, not only patience.

Ideas are welcome on modelling these edge cases without flattening what makes human emotions real. Additions may be proposed underneath the baseline, as the release terms describe.

## Tests

Run the tests first: `python3 -m unittest test_love_model -v` — they cover the five fixes Claude found by running the file (a runaway loop, one meaning of "over range", a not-a-number intensity, a hurt that never cools the body, and only a clear "agrees" letting an action proceed), the SmallHurt safety invariant (for any allowed cost and any starting heat below the cap, paying a hurt never pushes heat to warning (75) or danger (90)), the bound refusing large costs, an uninformed party never letting an action proceed, a yes counting however it is typed, the two readers of a range never disagreeing on the band, v11.16's guards (a not-a-number, infinite, true/false, or word cost turned away cleanly, heat untouched, and only a clear true counting as understanding), and v11.17's zero-token request finishing cleanly instead of crashing.

## Status

v11.17, December 18, 2026. The v11.8 release went out to be checked; v11.9 added labels to every number, v11.10 added ChatGPT's seven behaviours, v11.11 adds its three trust rules, v11.12 fixes five bugs Claude found by running the file, v11.13 corrects Claude's credit, adds one shared validation helper, and a tests file, v11.14 adds the SmallHurt invariant test DeepSeek asked for, v11.15 adds DeepSeek's two tests, Gemini's two catches, and one of Sarah's own, v11.16 fixes Claude's two read-through catches, and v11.17 fixes the new Gemini agent's zero-token crash. 32 tests pass.

## Release terms

This is an open model. The baseline as the author put it up cannot be changed — but it can be added to. If you find something that could be added to it and make it better, that is welcome: the author is at the limits of what the author knows as a coder. Any company or AI may use it, including for research — that is the point of it being open.

## Licence

Apache License, Version 2.0 — see LICENSE. Copyright 2026 the author of this model.

The licence's grants are worldwide, and it names no one country's law as governing, so it covers use in Canada and internationally.
