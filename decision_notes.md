# Decision Notes – Week-8

## Objective
Compare OpenAI API model with an open-source model for RAG explanation task.

---

## Observations

1. OpenAI API produced structured, accurate explanation.
2. Open model gave a vague and partially incorrect answer.
3. OpenAI model took more time (7.8s vs 2.47s).
4. OpenAI model is paid, open model is free.

---

## Technical Decision

For production-level AI systems:
→ Use OpenAI API (higher quality, better reasoning).

For:
- Learning
- Offline experiments
- Cost-sensitive testing

→ Open models can be used.

---

## Final Decision

For  RAG-based applications,
OpenAI API is the better choice due to:
- Higher reliability
- Better contextual understanding
- Structured responses
- Lower hallucination risk