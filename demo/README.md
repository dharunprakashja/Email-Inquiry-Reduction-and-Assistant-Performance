# GenAI University Admin Services — Streamlit Demo

Interactive reconstruction of:

> López-Galisteo, A.J. (2026). *Optimizing University Administrative Services with
> Generative AI: Evidence from Email Inquiry Reduction and Assistant Performance.*
> **Information** 2026, 17, 587. https://doi.org/10.3390/info17060587

## What it shows

1. **Phase 1 — Email Reduction dashboard**: the 538 → 423 (−21.4%) drop in email
   inquiries by category, % change, 95% CIs / p-values, and the shift in demand
   composition (internships ↓, Master's thesis ↑). *(Table 3)*
2. **Phase 2 — Gem AI Assistant**: a fully-offline retrieval-augmented assistant that
   drafts grounded replies from 9 "notebooks", classifies query complexity, and scores
   each draft against the 5-dimension rubric. *(Tables 1 & 2)*
3. **Performance Analytics**: rubric score distribution by complexity, Table 4 stats,
   the Figure 1 boxplot, outcome donut, and inter-rater reliability (κ = 0.78).
4. **Evaluation Corpus**: the 32 real queries with complexity labels and outcomes.

## Run it

```bash
cd "e:\PROJECT\Email Inquiry Reduction and Assistant Performance\demo"
pip install -r requirements.txt
streamlit run app.py
```

Then open the URL Streamlit prints (default http://localhost:8501).

## Notes

- The assistant needs **no API key** — it runs on an illustrative knowledge base.
- All headline numbers are transcribed from the paper; the regulatory passages and
  generated answers are plausible **reconstructions** (the paper does not publish them).
- See the **About** page in the app for a full real-vs-illustrative breakdown.

## Files

| File | Purpose |
|---|---|
| `app.py` | Streamlit UI (5 pages) |
| `data.py` | Datasets from the paper (Tables 3 & 4, performance) |
| `knowledge_base.py` | 9 notebooks + 32-query evaluation corpus |
| `assistant.py` | Offline RAG draft generation + rubric scoring |
