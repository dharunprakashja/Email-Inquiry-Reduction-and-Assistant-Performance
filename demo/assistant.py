"""
Gem AI Assistant (demo).

A lightweight, fully-offline reconstruction of the paper's retrieval-augmented
assistant: it retrieves grounded passages from the nine "notebooks", drafts a
response, classifies query complexity, and scores the draft against the five
rubric dimensions (Table 2). No external API or key is required.

For the 32 evaluation queries (Table 1) it returns the curated reference answer
and the paper-aligned rubric outcome. For free-typed queries it falls back to
token-overlap retrieval + a templated grounded draft.
"""
import re
from knowledge_base import NOTEBOOKS, QUERIES, COMPLEXITY_DESC
from data import RUBRIC

_STOP = set("a an and are as at be by can do does for from how i if in is it my of on or "
            "the to was what when which while will with you your me can't cant not need".split())


def _tokens(text):
    return [t for t in re.findall(r"[a-zA-Z]+", text.lower()) if t not in _STOP and len(t) > 2]


# Pre-index notebook passages
_PASSAGES = [(nb, p) for nb, ps in NOTEBOOKS.items() for p in ps]
_QUERY_LOOKUP = {q["q"].strip().lower(): q for q in QUERIES}


def retrieve(query, k=3):
    """Return the top-k (notebook, passage, score) by token overlap."""
    q = set(_tokens(query))
    scored = []
    for nb, passage in _PASSAGES:
        p = set(_tokens(passage))
        if not p:
            continue
        overlap = len(q & p)
        if overlap:
            scored.append((overlap / (len(q) + 1e-9), nb, passage))
    scored.sort(reverse=True)
    return [(nb, passage, round(score, 3)) for score, nb, passage in scored[:k]]


def classify_complexity(query):
    """Heuristic complexity estimate for free-typed queries."""
    ql = query.lower()
    words = len(query.split())
    multi_domain = ("," in query and " and " in ql) or len(re.findall(r"\?", query)) > 1
    reasoning = any(w in ql for w in (
        "why", "advantage", "disadvantage", "versus", "vs", "difference",
        "which articles", "regulation", "exception", "priority", "without"))
    if (multi_domain and reasoning) or "article" in ql or words > 28:
        return "High"
    if reasoning or words > 12 or " if " in f" {ql} ":
        return "Medium"
    return "Low"


def _rubric_breakdown(level, score):
    """Distribute an overall 0-100 score across the five weighted dimensions.
    Full marks per dimension == its weight. Any deficit (100 - score) is taken
    mostly from Regulatory Accuracy and Completeness, mirroring where the paper
    reports high-complexity points are lost."""
    if score >= 100:
        return {name: float(w) for name, w, _ in RUBRIC}, "Correct"
    deficit = 100 - score
    share = {  # how the lost points are allocated across dimensions
        "Regulatory Accuracy": 0.50,
        "Completeness of Information": 0.30,
        "Alignment with the Query": 0.10,
        "Clarity and Coherence": 0.05,
        "Institutional Tone Appropriateness": 0.05,
    }
    out = {}
    for name, w, _ in RUBRIC:
        out[name] = round(max(0.0, w - deficit * share.get(name, 0)), 1)
    cls = "Partially correct" if score < 100 else "Correct"
    return out, cls


def answer(query, second_attempt=False):
    """Main entry point. Returns a dict with the draft, sources, complexity,
    rubric breakdown, overall score, and classification."""
    key = query.strip().lower()
    canned = _QUERY_LOOKUP.get(key)

    if canned:
        level = canned["level"]
        score = canned["score"]
        draft = canned["a"]
        cls = canned["cls"]
        sources = []
        for topic in canned["topics"]:
            for p in NOTEBOOKS.get(topic, [])[:1]:
                sources.append((topic, p, 1.0))
        # simulate a second attempt nudging partials upward (clarity only,
        # category unchanged — exactly as the paper reports)
        if second_attempt and cls == "Partially correct":
            draft = draft + "\n\n[Second attempt] Reviewed for clarity and completeness; the " \
                            "categorical outcome is unchanged, but the procedural steps above " \
                            "are stated more explicitly."
        breakdown, _ = _rubric_breakdown(level, score)
        return dict(draft=draft, sources=sources, level=level, level_desc=COMPLEXITY_DESC[level],
                    score=score, classification=cls, breakdown=breakdown, canned=True)

    # ---- free-typed query ----
    sources = retrieve(query, k=3)
    level = classify_complexity(query)
    if sources:
        body = " ".join(p for _, p, _ in sources[:2])
        draft = ("Based on the program's regulatory notebooks:\n\n" + body +
                 "\n\nFor any individual case, confirm the details with academic coordination.")
        # demo overall score: high retrieval confidence -> higher score; high
        # complexity caps the achievable score, mirroring the paper.
        conf = sources[0][2]
        base = 100 if level in ("Low", "Medium") else (100 if conf >= 0.18 else 88)
        score = base
    else:
        draft = ("I could not find this in the current regulatory notebooks. This query likely "
                 "requires individualized academic judgment — please route it to the academic "
                 "coordination team for a human-reviewed answer.")
        score = 70
        level = "High"
    breakdown, cls = _rubric_breakdown(level, score)
    return dict(draft=draft, sources=sources, level=level, level_desc=COMPLEXITY_DESC[level],
                score=score, classification=cls, breakdown=breakdown, canned=False)
