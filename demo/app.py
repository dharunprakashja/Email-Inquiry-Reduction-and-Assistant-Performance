"""
Interactive demo of:
López-Galisteo, A.J. (2026). "Optimizing University Administrative Services with
Generative AI: Evidence from Email Inquiry Reduction and Assistant Performance."
Information 2026, 17, 587.

Run with:  streamlit run app.py
"""
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data import (EMAIL_INQUIRIES, EMAIL_TOTAL, RUBRIC_SCORES, SCORE_POINTS,
                  PERFORMANCE, RUBRIC, CONTEXT)
from knowledge_base import QUERIES, NOTEBOOKS, COMPLEXITY_DESC
from assistant import answer

st.set_page_config(page_title="GenAI University Admin Demo", page_icon="🎓", layout="wide")

PALETTE = {"down": "#2E8B57", "up": "#C0392B", "neutral": "#2C7BE5"}

st.sidebar.title("🎓 GenAI Admin Services")
st.sidebar.caption("Demo of *Information* 2026, 17, 587")
page = st.sidebar.radio(
    "Navigate",
    ["Overview",
     "Phase 1 · Email Reduction",
     "Phase 2 · Gem AI Assistant",
     "Performance Analytics",
     "Evaluation Corpus",
     "About"],
)
st.sidebar.markdown("---")
st.sidebar.markdown(
    f"**Context**\n\n{CONTEXT['institution']}\n\n"
    f"- {CONTEXT['specializations']} specializations\n"
    f"- ~{CONTEXT['students_per_year']} students/year\n"
    f"- {CONTEXT['notebooks']} NotebookLM repositories\n"
    f"- DOI: {CONTEXT['doi']}")


# ---------------------------------------------------------------- helpers
def email_df():
    cols = ["Category", "2024/25", "2025/26", "% Change", "Count Ratio",
            "CI low", "CI high", "p-value"]
    df = pd.DataFrame(EMAIL_INQUIRIES, columns=cols)
    return df


# ============================================================== OVERVIEW
if page == "Overview":
    st.title("Optimizing University Administrative Services with Generative AI")
    st.markdown(
        "An interactive reconstruction of the two-phase study: **(1)** the effect of "
        "student-facing **NotebookLM** repositories on email-inquiry volume, and **(2)** "
        "the performance of the internal **Gem AI assistant** that drafts replies to "
        "administrative queries.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total emails", f"{EMAIL_TOTAL[2]}", f"{EMAIL_TOTAL[3]}% vs {EMAIL_TOTAL[1]}",
              delta_color="inverse")
    c2.metric("Assistant accuracy", f"{PERFORMANCE['pct_correct']}%",
              f"{PERFORMANCE['correct']}/{PERFORMANCE['n_queries']} correct")
    c3.metric("Mean rubric score", f"{PERFORMANCE['mean_score']}/100")
    c4.metric("Incorrect answers", PERFORMANCE["incorrect"], "0 critical errors",
              delta_color="off")

    st.markdown("---")
    a, b = st.columns(2)
    with a:
        st.subheader("Phase 1 — Email inquiry reduction")
        st.markdown(
            f"- Total inquiries **{EMAIL_TOTAL[1]} → {EMAIL_TOTAL[2]}** "
            f"(**{EMAIL_TOTAL[3]}%**, p<0.001)\n"
            "- Largest *relative* drops in codified topics: evaluation **−72%**, "
            "attendance exemption **−67%**, schedules **−52%**\n"
            "- Largest *absolute* drop: internships **−108 emails** (−37%)\n"
            "- ⚠️ Master's Thesis inquiries **rose +33.8%** — demand shifted to "
            "individualized questions")
    with b:
        st.subheader("Phase 2 — Assistant performance")
        st.markdown(
            f"- **{PERFORMANCE['correct']}** correct, **{PERFORMANCE['partially_correct']}** "
            f"partially correct, **{PERFORMANCE['incorrect']}** incorrect\n"
            "- Perfect 100/100 on **all** low- & medium-complexity queries\n"
            "- High complexity: M=93.6, SD=13.0 (range 65–100)\n"
            f"- Blind external evaluators: **{PERFORMANCE['agreement_pct']}%** agreement, "
            f"κ={PERFORMANCE['cohens_kappa']}")

    st.info("Use the sidebar to explore the dashboards and chat with the assistant. "
            "All numbers are transcribed from the paper; the assistant runs fully offline "
            "on an illustrative knowledge base.")


# ====================================================== PHASE 1: EMAIL
elif page == "Phase 1 · Email Reduction":
    st.title("Phase 1 · Impact of NotebookLM on Email Inquiry Volume")
    st.caption("First semester (Sep–Dec): 2024/25 baseline vs 2025/26 intervention — Table 3")

    df = email_df()

    t1, t2, t3 = st.columns(3)
    t1.metric("2024/25 total", EMAIL_TOTAL[1])
    t2.metric("2025/26 total", EMAIL_TOTAL[2], f"{EMAIL_TOTAL[3]}%", delta_color="inverse")
    t3.metric("Net change", EMAIL_TOTAL[2] - EMAIL_TOTAL[1])

    st.markdown("### Volume by category")
    melt = df.melt(id_vars="Category", value_vars=["2024/25", "2025/26"],
                   var_name="Year", value_name="Emails")
    fig = px.bar(melt, x="Category", y="Emails", color="Year", barmode="group",
                 color_discrete_map={"2024/25": "#95a5a6", "2025/26": PALETTE["neutral"]})
    fig.update_layout(xaxis_tickangle=-25, height=460, legend_title="")
    st.plotly_chart(fig, use_container_width=True)

    cL, cR = st.columns(2)
    with cL:
        st.markdown("### % change by category")
        colors = [PALETTE["up"] if v > 0 else PALETTE["down"] for v in df["% Change"]]
        figc = go.Figure(go.Bar(x=df["% Change"], y=df["Category"], orientation="h",
                                marker_color=colors,
                                text=[f"{v:+.1f}%" for v in df["% Change"]],
                                textposition="outside"))
        figc.update_layout(height=420, xaxis_title="% change", margin=dict(l=10))
        st.plotly_chart(figc, use_container_width=True)
    with cR:
        st.markdown("### Statistical significance")
        st.caption("Bars = 95% CI for % change. Significant when the interval excludes 0.")
        figci = go.Figure()
        for _, r in df.iterrows():
            sig = r["p-value"] < 0.05
            figci.add_trace(go.Scatter(
                x=[r["CI low"], r["CI high"]], y=[r["Category"], r["Category"]],
                mode="lines+markers",
                line=dict(color=PALETTE["down"] if sig else "#b0b0b0", width=4),
                marker=dict(size=6), showlegend=False))
            figci.add_trace(go.Scatter(x=[r["% Change"]], y=[r["Category"]], mode="markers",
                                       marker=dict(color="black", size=9, symbol="diamond"),
                                       showlegend=False))
        figci.add_vline(x=0, line_dash="dash", line_color="gray")
        figci.update_layout(height=420, xaxis_title="% change (95% CI)", margin=dict(l=10))
        st.plotly_chart(figci, use_container_width=True)

    st.markdown("### Data table")
    styled = df.copy()
    styled["Significant (p<0.05)"] = styled["p-value"].apply(lambda p: "✅" if p < 0.05 else "—")
    st.dataframe(styled, use_container_width=True, hide_index=True)

    st.markdown("### Shift in the *composition* of demand")
    cc1, cc2 = st.columns(2)
    for col, year, key in [(cc1, "2024/25", "2024/25"), (cc2, "2025/26", "2025/26")]:
        share = df[["Category", key]].copy()
        figp = px.pie(share, names="Category", values=key, hole=0.45, title=year)
        figp.update_layout(height=360, showlegend=False)
        figp.update_traces(textinfo="percent")
        col.plotly_chart(figp, use_container_width=True)
    st.success("Internships fell from **54.1% → 43.3%** of all inquiries while Master's Thesis "
               "rose from **28.1% → 47.7%**: as codified questions are absorbed by self-service, "
               "the residual demand concentrates on individualized, judgment-heavy cases.")


# ================================================= PHASE 2: ASSISTANT
elif page == "Phase 2 · Gem AI Assistant":
    st.title("Phase 2 · Gem AI Assistant")
    st.caption("Retrieval-augmented draft generation grounded in 9 regulatory notebooks, "
               "scored against the 5-dimension rubric (Table 2).")

    st.markdown("**Try a sample query** (the 32 evaluation cases from Table 1) or type your own:")
    sample = st.selectbox(
        "Sample queries",
        ["— type my own below —"] + [f"[{q['level']}] {q['id']}  {q['q']}" for q in QUERIES],
        index=0)

    default = ""
    if sample != "— type my own below —":
        qid = sample.split("]")[1].split()[0]
        default = next(q["q"] for q in QUERIES if q["id"] == qid)

    query = st.text_area("Student / staff inquiry", value=default, height=90,
                         placeholder="e.g. Is class attendance mandatory?")
    c1, c2 = st.columns([1, 3])
    go_btn = c1.button("Generate draft response", type="primary")
    two_attempt = c2.checkbox("Enable two-attempt self-correction protocol", value=True)

    if go_btn and query.strip():
        res = answer(query, second_attempt=two_attempt)

        lvl_color = {"Low": "🟢", "Medium": "🟡", "High": "🔴"}[res["level"]]
        cls_color = {"Correct": "✅", "Partially correct": "🟠"}[res["classification"]]

        m1, m2, m3 = st.columns(3)
        m1.metric("Estimated complexity", f"{lvl_color} {res['level']}")
        m2.metric("Rubric score", f"{res['score']}/100")
        m3.metric("Classification", f"{cls_color} {res['classification']}")
        st.caption(res["level_desc"])

        st.markdown("#### 📝 Draft response (for staff review before sending)")
        st.success(res["draft"])

        st.markdown("#### 📚 Retrieved sources (grounding)")
        if res["sources"]:
            for nb, passage, score in res["sources"]:
                with st.expander(f"📓 {nb}  ·  relevance {score}"):
                    st.write(passage)
        else:
            st.write("No grounding passage matched — routed to human coordination.")

        st.markdown("#### 📊 Rubric breakdown")
        bd = res["breakdown"]
        rub = pd.DataFrame(
            [(name, w, bd[name], desc) for name, w, desc in RUBRIC],
            columns=["Dimension", "Max (weight)", "Awarded", "Description"])
        figr = go.Figure()
        figr.add_trace(go.Bar(name="Awarded", x=rub["Dimension"], y=rub["Awarded"],
                              marker_color=PALETTE["neutral"]))
        figr.add_trace(go.Bar(name="Max", x=rub["Dimension"], y=rub["Max (weight)"],
                              marker_color="rgba(150,150,150,0.35)"))
        figr.update_layout(barmode="overlay", height=330, yaxis_title="points",
                           legend=dict(orientation="h"))
        st.plotly_chart(figr, use_container_width=True)
        st.dataframe(rub, use_container_width=True, hide_index=True)

        if res["classification"] == "Partially correct":
            st.warning("⚠️ High-complexity limitation: points lost on regulatory precision / "
                       "completeness (e.g., exact article citation or quantitative thresholds). "
                       "Per the paper, a second attempt improves clarity but does **not** change "
                       "the categorical outcome — keep human-in-the-loop here.")
    elif go_btn:
        st.error("Please enter a query.")


# ============================================= PERFORMANCE ANALYTICS
elif page == "Performance Analytics":
    st.title("Performance Analytics")
    st.caption("Rubric-based scoring across complexity levels — Table 4 & Figure 1")

    sc = pd.DataFrame(RUBRIC_SCORES,
                      columns=["Level", "n", "Mean", "SD", "CI low", "CI high", "Min", "Max"])

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Mean score (all)", f"{PERFORMANCE['mean_score']}/100")
    k2.metric("Correct", f"{PERFORMANCE['correct']}", f"{PERFORMANCE['pct_correct']}%")
    k3.metric("Partially correct", f"{PERFORMANCE['partially_correct']}",
              f"{PERFORMANCE['pct_partial']}%")
    k4.metric("2nd attempts triggered", PERFORMANCE["second_attempts"])

    cL, cR = st.columns(2)
    with cL:
        st.markdown("### Score distribution by complexity (Figure 1)")
        rows = []
        for lvl, pts in SCORE_POINTS.items():
            rows += [{"Level": f"{lvl} complexity", "Score": p} for p in pts]
        box = pd.DataFrame(rows)
        figb = px.box(box, x="Level", y="Score", points="all", color="Level",
                      color_discrete_sequence=["#2E8B57", "#2C7BE5", "#C0392B"])
        figb.update_layout(height=420, showlegend=False, yaxis_range=[60, 102])
        st.plotly_chart(figb, use_container_width=True)
        st.caption("Low & medium: fully concentrated at 100 (SD=0). High: wider spread with "
                   "two low outliers (~65, ~75).")
    with cR:
        st.markdown("### Mean score ± SD")
        figm = go.Figure(go.Bar(
            x=sc["Level"], y=sc["Mean"],
            error_y=dict(type="data", array=sc["SD"]),
            marker_color=["#2E8B57", "#2C7BE5", "#C0392B"],
            text=[f"{m:.1f}" for m in sc["Mean"]], textposition="outside"))
        figm.update_layout(height=420, yaxis_title="Mean rubric score", yaxis_range=[0, 110])
        st.plotly_chart(figm, use_container_width=True)

    st.markdown("### Descriptive statistics (Table 4)")
    st.dataframe(sc, use_container_width=True, hide_index=True)

    st.markdown("### Outcome breakdown")
    o1, o2 = st.columns([1, 1])
    with o1:
        donut = px.pie(
            names=["Correct", "Partially correct", "Incorrect"],
            values=[PERFORMANCE["correct"], PERFORMANCE["partially_correct"],
                    PERFORMANCE["incorrect"]],
            hole=0.55, color_discrete_sequence=["#2E8B57", "#E67E22", "#C0392B"])
        donut.update_layout(height=340)
        st.plotly_chart(donut, use_container_width=True)
    with o2:
        st.markdown("#### Inter-rater reliability (blind external evaluators)")
        st.metric("Agreement", f"{PERFORMANCE['agreement_pct']}%", "31 / 32 cases")
        st.metric("Cohen's κ", PERFORMANCE["cohens_kappa"], "substantial agreement")
        st.caption("The single disagreement was correct vs. partially-correct on one "
                   "high-complexity query — resolved by consensus.")


# ================================================ EVALUATION CORPUS
elif page == "Evaluation Corpus":
    st.title("Evaluation Corpus · 32 Real Queries (Table 1)")
    st.caption("Purposively sampled, anonymized; classified Low / Medium / High complexity.")

    levels = st.multiselect("Filter by complexity", ["Low", "Medium", "High"],
                            default=["Low", "Medium", "High"])
    rows = [dict(ID=q["id"], Complexity=q["level"], Query=q["q"],
                 Score=q["score"], Outcome=q["cls"], Topics=", ".join(q["topics"]))
            for q in QUERIES if q["level"] in levels]
    df = pd.DataFrame(rows)

    counts = df["Complexity"].value_counts().reindex(["Low", "Medium", "High"]).fillna(0).astype(int)
    cc = st.columns(3)
    cc[0].metric("Low", counts.get("Low", 0))
    cc[1].metric("Medium", counts.get("Medium", 0))
    cc[2].metric("High", counts.get("High", 0))

    st.dataframe(df, use_container_width=True, hide_index=True,
                 column_config={"Score": st.column_config.ProgressColumn(
                     "Score", min_value=0, max_value=100, format="%d")})

    with st.expander("Complexity coding scheme (Section 2.5)"):
        for lvl in ["Low", "Medium", "High"]:
            st.markdown(f"**{lvl}** — {COMPLEXITY_DESC[lvl]}")


# ============================================================ ABOUT
elif page == "About":
    st.title("About this demo")
    st.markdown(f"""
This app reconstructs the study:

> **López-Galisteo, A.J. (2026).** *Optimizing University Administrative Services with
> Generative AI: Evidence from Email Inquiry Reduction and Assistant Performance.*
> **Information** 2026, 17, 587. https://doi.org/{CONTEXT['doi']}

**What is real vs. illustrative**

| Element | Source |
|---|---|
| Email-volume figures (Table 3) | Transcribed from the paper |
| Rubric & weights (Table 2) | Transcribed from the paper |
| Score statistics (Table 4) | Transcribed from the paper |
| 32 queries + complexity (Table 1) | Transcribed from the paper |
| Headline performance (κ, accuracy, means) | Transcribed from the paper |
| Knowledge-base passages & generated answers | **Illustrative reconstruction** — the paper does not publish the regulations or the model outputs |
| Per-response boxplot points | Reconstructed to match Table 4 (M, SD, range) |

**Architecture of the demo**
- `data.py` — datasets from the paper
- `knowledge_base.py` — 9 notebooks + the 32-query corpus
- `assistant.py` — offline retrieval-augmented draft + rubric scoring
- `app.py` — this Streamlit UI

The assistant runs **fully offline**; no API key is required. It mirrors the paper's
finding: near-perfect on low/medium-complexity, codifiable queries, with precision
losses concentrated in high-complexity cases that need exact legal referencing or
multi-domain reasoning — where human-in-the-loop review remains essential.
""")
    st.caption("Demo built for educational/illustrative purposes. Not affiliated with URJC or MDPI.")
