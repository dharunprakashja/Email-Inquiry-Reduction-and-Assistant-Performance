"""
Datasets reproduced from:
López-Galisteo, A.J. (2026). "Optimizing University Administrative Services with
Generative AI: Evidence from Email Inquiry Reduction and Assistant Performance."
Information 2026, 17, 587. https://doi.org/10.3390/info17060587

All figures below are transcribed from Table 3 (email volume) and Table 4
(rubric scores) of the paper.
"""

# --- Table 3: Distribution of email enquiries by typology and academic year ---
# (September–December, 2024/2025 vs 2025/2026)
EMAIL_INQUIRIES = [
    # category, 2024/25, 2025/26, % change, count ratio, ci_low, ci_high, p_value
    ("Academic exemption from class attendance", 30, 10, -66.7, 0.33, -83.7, -31.8, 0.0026),
    ("Credit validation and recognition",        12,  7, -41.7, 0.58, -77.0,  48.2, 0.2571),
    ("External academic internships",           291, 183, -37.1, 0.63, -47.7, -24.3, 0.0009),
    ("Evaluation (regulation)",                   25,  7, -72.0, 0.28, -87.9, -35.3, 0.0029),
    ("Class schedule",                            29, 14, -51.7, 0.48, -74.5,  -8.6, 0.0252),
    ("Master's Thesis Course",                   151, 202,  33.8, 1.34,   8.3,  65.2, 0.0068),
]

EMAIL_TOTAL = ("Total", 538, 423, -21.4, 0.49, -30.8, -10.7, 0.0009)

# --- Table 4: Descriptive statistics of rubric-based scores by complexity ---
RUBRIC_SCORES = [
    # level, n, mean, sd, ci_low, ci_high, min, max
    ("Low",     7, 100.0,  0.00, 100.0, 100.0, 100, 100),
    ("Medium", 14, 100.0,  0.00, 100.0, 100.0, 100, 100),
    ("High",   11,  93.6, 13.00,  84.9, 100.0,  65, 100),
]

# Per-response scores used to render the Figure 1 boxplot (illustrative
# reconstruction consistent with Table 4: Low/Medium all 100; High M=93.6,
# SD=13.0, range 65-100, with two low outliers ~65 and ~75).
SCORE_POINTS = {
    "Low":    [100, 100, 100, 100, 100, 100, 100],
    "Medium": [100] * 14,
    "High":   [100, 100, 100, 100, 100, 100, 100, 100, 90, 75, 65],
}

# --- Headline performance numbers (Section 3.2) ---
PERFORMANCE = {
    "n_queries": 32,
    "correct": 29,
    "partially_correct": 3,
    "incorrect": 0,
    "mean_score": 97.81,
    "pct_correct": 90.63,
    "pct_partial": 9.37,
    "second_attempts": 3,
    "agreement_pct": 96.88,
    "cohens_kappa": 0.78,
}

# --- Evaluation rubric (Table 2) ---
RUBRIC = [
    ("Regulatory Accuracy", 30,
     "Alignment of the response with official regulations and institutional rules"),
    ("Alignment with the Query", 20,
     "Degree to which the response directly addresses the user's question"),
    ("Completeness of Information", 20,
     "Extent to which the response provides all necessary information"),
    ("Clarity and Coherence", 15,
     "Logical structure and comprehensibility of the response"),
    ("Institutional Tone Appropriateness", 15,
     "Suitability of tone for academic-administrative communication"),
]

# Context / study metadata (Section 2.2)
CONTEXT = {
    "institution": "University Master's in Teacher Training, Rey Juan Carlos University (Spain)",
    "specializations": 15,
    "students_per_year": 600,
    "period": "First semester (September–December)",
    "baseline_year": "2024/2025 (no GenAI)",
    "intervention_year": "2025/2026 (NotebookLM + Gem AI assistant)",
    "notebooks": 9,
    "doi": "10.3390/info17060587",
}
