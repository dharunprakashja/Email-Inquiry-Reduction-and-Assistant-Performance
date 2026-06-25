# Project in Plain Language

A simple explanation of the project, based on the paper:
*López-Galisteo, A.J. (2026). "Optimizing University Administrative Services with
Generative AI: Evidence from Email Inquiry Reduction and Assistant Performance."
Information 2026, 17, 587.*

---

## The problem

A university master's program (teacher training, ~600 students) was **drowning in
repetitive emails**. Students kept asking the same admin questions over and over:

- "Is attendance mandatory?"
- "When are internships?"
- "How many thesis defense chances do I get?"

Staff had to answer each one by hand — slow, exhausting, and answers weren't always
consistent.

---

## The idea

Use **AI assistants** to handle the boring, repetitive questions — so humans only deal
with the tricky cases.

They built two things:

1. **NotebookLM notebooks** → a self-service AI students can ask directly (like a smart
   FAQ trained on the program's actual rules).
2. **Gem AI assistant** → an internal tool that *drafts* email replies for staff, who then
   check and send them.

---

## What happened (the results)

**Emails dropped 21%** (538 → 423 in one semester). The biggest drops were in
"rulebook" topics:

| Topic | Change |
|---|---|
| Exam / evaluation questions | **−72%** |
| Attendance exemption | **−67%** |
| Class schedules | **−52%** |
| Internships (biggest in raw numbers: −108 emails) | **−37%** |
| Master's thesis questions | **+34% (went UP)** |

Why did thesis questions go **up**? Those need personal judgment ("is my topic good?"),
which AI can't fully handle. So the AI cleared out the easy questions and left humans to
focus on the hard, human ones.

**The AI's answers were graded:** 29 of 32 fully correct, **0 wrong**. Near-perfect on
easy/medium questions, slightly weaker on complex ones (e.g., citing exact legal article
numbers).

---

## Concrete examples

### Example 1 — Easy question ✅
**Student asks:** *"Is class attendance mandatory?"*

**AI answers:** *"Generally yes, but you can request an exemption per subject within the
official window. It doesn't waive your exams."*

→ **Perfect score (100/100).**

### Example 2 — Hard question ⚠️
**Student asks:** *"Which specific regulations and articles support these restrictions?"*

**AI answers:** Gives the right general idea but **can't cite the exact article number.**

→ **Marked "partially correct" — a human should double-check this one.**

---

## The takeaway

> AI is great as a **first-line filter** for routine, rule-based questions. It saves staff
> time and answers students instantly — but humans must stay in the loop for complex,
> judgment-heavy cases.

---

## The demo

A working Streamlit demo of all this lives in the [`demo/`](demo/) folder — email-reduction
charts plus a live AI assistant you can question and watch score itself.

```bash
cd demo
pip install -r requirements.txt
streamlit run app.py
```
