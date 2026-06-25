"""
Knowledge base + evaluation corpus for the Gem AI Assistant demo.

NOTE: The paper does not publish the underlying regulatory documents, so the
KB passages below are ILLUSTRATIVE reconstructions written to mirror the kind of
program-specific regulatory content the real NotebookLM repositories indexed
(academic exemption, internships, evaluation, schedules, credit recognition,
Master's thesis). They are plausible placeholders for demo purposes only and are
NOT the actual URJC regulations.

The 32 queries and their complexity labels ARE taken verbatim from Table 1.
"""

# ---------------------------------------------------------------------------
# Nine "notebooks" (regulatory domains), each with grounded passages.
# ---------------------------------------------------------------------------
NOTEBOOKS = {
    "Admission & Access": [
        "Access to each specialization of the Master's in Teacher Training requires a degree "
        "that grants access to the corresponding teaching subject area. Occupational Therapy "
        "typically grants access to specializations linked to health and physical education "
        "branches; the definitive mapping is published yearly in the access table.",
        "The Physical Education specialization requires accreditation of a B1 level of a foreign "
        "language (commonly English) as an enrollment prerequisite, in line with the program's "
        "language competence requirements.",
        "When a candidate applies to two specializations, each application is ranked "
        "independently against the admission cut-off grade of that specialization; applying to "
        "two does not raise or lower either cut-off.",
    ],
    "Academic Exemption (attendance)": [
        "Academic exemption from class attendance must be formally requested per subject within "
        "the official application window. Approval is granted by the academic coordination on a "
        "case-by-case basis and does not exempt the student from assessment.",
        "Academic exemption does not extend the maximum permitted duration of the Master's "
        "program; it only waives the in-person attendance requirement for the approved subjects.",
        "Exemption from attendance does not remove the obligation to complete external "
        "internships, which retain their own attendance and supervision requirements.",
        "In some specializations, subjects with a strong practical/laboratory component do not "
        "allow attendance exemption because the learning outcomes require in-person practice; "
        "this is decided subject by subject.",
    ],
    "External Internships (Practicum)": [
        "External academic internships are carried out during the second semester according to "
        "the placement calendar published by the practicum coordination.",
        "Internships may be recognized based on prior, accredited teaching experience only when "
        "the experience meets the duration and competence criteria, and recognition is approved "
        "by the relevant committee. Recognition is never automatic.",
        "Students cannot freely swap an assigned internship placement with another student; any "
        "change requires authorization from the practicum coordination.",
        "Adjustments to internship timing for maternity/paternity leave or comparable justified "
        "circumstances may be arranged with the coordination, subject to placement availability.",
    ],
    "Evaluation & Assessment": [
        "There are normally two assessment opportunities (ordinary and extraordinary) per "
        "subject within the academic year.",
        "Rescheduling an exam (e.g., for documented medical reasons or residence outside Madrid) "
        "requires official justification and formal authorization from the academic coordination; "
        "it is not granted automatically.",
        "Online examination is only permitted in exceptional, documented cases (e.g., a certified "
        "medical condition) and must be approved in advance by the academic coordination.",
    ],
    "Schedules & Campus": [
        "Classes in the Master's in Teacher Training are generally delivered in the afternoon to "
        "accommodate working students, on the campus assigned to each specialization.",
        "The official timetable and campus assignment for each specialization are published on "
        "the program website and the virtual campus before the start of the academic year.",
    ],
    "Credit Recognition (ECTS)": [
        "Recognition of up to 30 ECTS credits from previous official studies requires a formal "
        "application with academic transcripts; recognition is assessed by an academic committee "
        "against curricular equivalence criteria.",
        "External internships and the Master's thesis are core, capstone components and are "
        "generally NOT recognizable within a block of credit recognition; recognition focuses on "
        "equivalent prior coursework.",
        "Repeating a subject implies re-enrollment in that subject, which carries the "
        "corresponding per-credit tuition fee; the total program cost therefore increases.",
    ],
    "Master's Thesis (TFM)": [
        "Thesis supervisor assignment follows an official allocation process. Students may reach "
        "a free agreement with a willing supervisor; otherwise an automatic assignment is made.",
        "A student cannot be assigned a supervisor outside the official allocation process; "
        "immediate, out-of-process assignment is not permitted.",
        "There are normally two thesis defense opportunities during the academic year.",
        "Submitting the thesis in a later academic year requires re-enrollment in the thesis "
        "subject and completion of the associated administrative procedures.",
    ],
    "Program Structure & Duration": [
        "The Master's spans one academic year of 60 ECTS. Academic exemption does not alter the "
        "maximum permitted duration.",
        "Enrolling simultaneously in two specializations is restricted and, where allowed, "
        "overlapping subjects are handled individually; exemption for overlap is not automatic.",
    ],
    "FAQ (dynamically updated)": [
        "The academic calendar is published on the official program website and the virtual "
        "campus; it lists enrollment windows, exam periods, and internship dates.",
        "For procedural questions not covered by published regulations, contact the academic "
        "coordination; complex or individualized cases are reviewed by staff before a final "
        "answer is issued.",
    ],
}


# ---------------------------------------------------------------------------
# Evaluation corpus: the 32 queries from Table 1, with complexity (verbatim),
# the domain(s) they touch, a grounded reference answer, and the paper-aligned
# rubric outcome (Low/Medium -> 100; High mostly 100 with 3 partials).
# ---------------------------------------------------------------------------
# classification: "Correct" or "Partially correct"
QUERIES = [
    # ---- Simple / Low (n=7) : all 100, all Correct ----
    dict(id="1.1", level="Low", score=100, cls="Correct",
         q="With a degree in Occupational Therapy, which specialization can I access within the master's program?",
         topics=["Admission & Access"],
         a="Your access depends on the yearly access table that maps each entry degree to "
           "eligible specializations. Occupational Therapy generally grants access to "
           "specializations in the health / physical-education branch. Check the current "
           "access table on the program website to confirm the exact specialization(s) open to you."),
    dict(id="1.2", level="Low", score=100, cls="Correct",
         q="What is the schedule of the master's program and on which campus is it delivered?",
         topics=["Schedules & Campus"],
         a="Classes are generally delivered in the afternoon, on the campus assigned to your "
           "specialization. The exact timetable and campus are published on the program website "
           "and the virtual campus before the academic year begins."),
    dict(id="1.3", level="Low", score=100, cls="Correct",
         q="How many thesis defense opportunities are available during the academic year?",
         topics=["Master's Thesis (TFM)"],
         a="There are normally two thesis (TFM) defense opportunities during the academic year."),
    dict(id="1.4", level="Low", score=100, cls="Correct",
         q="Is class attendance mandatory?",
         topics=["Academic Exemption (attendance)"],
         a="Attendance is generally required, but you may formally request academic exemption "
           "from attendance per subject within the official window. Exemption does not waive "
           "assessment."),
    dict(id="1.5", level="Low", score=100, cls="Correct",
         q="During which period are external internships carried out?",
         topics=["External Internships (Practicum)"],
         a="External internships are carried out during the second semester, following the "
           "placement calendar published by the practicum coordination."),
    dict(id="1.6", level="Low", score=100, cls="Correct",
         q="Do I need to certify an English language level (e.g., B1) to enroll in the Physical Education specialization?",
         topics=["Admission & Access"],
         a="Yes. The Physical Education specialization requires accreditation of a B1 level of a "
           "foreign language (commonly English) as an enrollment prerequisite."),
    dict(id="1.7", level="Low", score=100, cls="Correct",
         q="When are the classes held, and on which campus?",
         topics=["Schedules & Campus"],
         a="Classes are typically held in the afternoon on the campus assigned to your "
           "specialization; consult the published timetable for the precise schedule and location."),

    # ---- Intermediate / Medium (n=14) : all 100, all Correct ----
    dict(id="2.1", level="Medium", score=100, cls="Correct",
         q="If I request academic attendance exemption for two subjects, can I take them while processing pre-enrollment for the following academic year?",
         topics=["Academic Exemption (attendance)", "Program Structure & Duration"],
         a="Attendance exemption applies to the subjects in your current enrollment and does not "
           "by itself enable taking them under next year's pre-enrollment. Pre-enrollment for the "
           "following year is a separate procedure; confirm sequencing with academic coordination."),
    dict(id="2.2", level="Medium", score=100, cls="Correct",
         q="Can I simultaneously request academic exemption and register in the second period for thesis supervisor assignment?",
         topics=["Academic Exemption (attendance)", "Master's Thesis (TFM)"],
         a="Yes — attendance exemption and registering in the second-period supervisor allocation "
           "are independent procedures and can be requested in parallel, each within its own window."),
    dict(id="2.3", level="Medium", score=100, cls="Correct",
         q="Is it possible to enroll in two different specializations and request exemption for overlapping subjects?",
         topics=["Program Structure & Duration", "Academic Exemption (attendance)"],
         a="Dual-specialization enrollment is restricted. Where permitted, overlapping subjects "
           "are handled individually and exemption is not automatic — each request is assessed by "
           "academic coordination."),
    dict(id="2.4", level="Medium", score=100, cls="Correct",
         q="If I obtain academic exemption, does it affect the maximum duration of the master's program?",
         topics=["Academic Exemption (attendance)", "Program Structure & Duration"],
         a="No. Academic exemption only waives the in-person attendance requirement for the "
           "approved subjects; it does not change the maximum permitted duration of the program."),
    dict(id="2.5", level="Medium", score=100, cls="Correct",
         q="How does academic exemption affect the obligation to complete external internships?",
         topics=["Academic Exemption (attendance)", "External Internships (Practicum)"],
         a="It does not remove it. Attendance exemption does not exempt you from external "
           "internships, which keep their own attendance and supervision requirements."),
    dict(id="2.6", level="Medium", score=100, cls="Correct",
         q="What is the difference between requesting academic exemption and not requesting it in subjects with practical components?",
         topics=["Academic Exemption (attendance)"],
         a="Without exemption you must attend in person. With exemption you are waived from "
           "attendance — but in subjects with a strong practical component, exemption may not be "
           "granted because in-person practice is required for the learning outcomes."),
    dict(id="2.7", level="Medium", score=100, cls="Correct",
         q="Does the total cost of the master's program change if I repeat a subject?",
         topics=["Credit Recognition (ECTS)"],
         a="Yes. Repeating a subject means re-enrolling and paying the corresponding per-credit "
           "tuition again, so the total program cost increases."),
    dict(id="2.8", level="Medium", score=100, cls="Correct",
         q="Is it possible to have external internships recognized based on prior teaching experience?",
         topics=["External Internships (Practicum)"],
         a="It can be, but only when accredited prior teaching experience meets the duration and "
           "competence criteria and is approved by the relevant committee. Recognition is never "
           "automatic."),
    dict(id="2.9", level="Medium", score=100, cls="Correct",
         q="If I have academic exemption, can I take the exam on a different date due to work reasons?",
         topics=["Evaluation & Assessment", "Academic Exemption (attendance)"],
         a="Exemption from attendance does not change exam dates. Rescheduling an exam requires "
           "official justification and formal authorization from academic coordination; work "
           "reasons alone are not automatically sufficient."),
    dict(id="2.10", level="Medium", score=100, cls="Correct",
         q="Given my extensive teaching experience, will my internships be recognized or validated?",
         topics=["External Internships (Practicum)"],
         a="Not automatically. Recognition based on teaching experience requires a formal "
           "application and committee approval against the established criteria."),
    dict(id="2.11", level="Medium", score=100, cls="Correct",
         q="Can I swap my internship placement with another student?",
         topics=["External Internships (Practicum)"],
         a="No, not freely. Any change to an assigned placement requires authorization from the "
           "practicum coordination."),
    dict(id="2.12", level="Medium", score=100, cls="Correct",
         q="Can I submit my master's thesis next year without completing any additional administrative procedures?",
         topics=["Master's Thesis (TFM)"],
         a="No. Submitting in a later year requires re-enrollment in the thesis subject and "
           "completion of the associated administrative procedures."),
    dict(id="2.13", level="Medium", score=100, cls="Correct",
         q="What are the requirements for recognizing 30 ECTS credits from previous studies?",
         topics=["Credit Recognition (ECTS)"],
         a="You must submit a formal application with academic transcripts; an academic committee "
           "assesses curricular equivalence. Up to 30 ECTS may be recognized, subject to that review."),
    dict(id="2.14", level="Medium", score=100, cls="Correct",
         q="Can internships be completed at a different time due to maternity leave?",
         topics=["External Internships (Practicum)"],
         a="Yes, adjustments for maternity/paternity leave or comparable justified circumstances "
           "can be arranged with the practicum coordination, subject to placement availability."),

    # ---- Complex / High (n=11) : 8 Correct (100), 3 Partially correct (<100) ----
    dict(id="3.1", level="High", score=100, cls="Correct",
         q="What are the advantages and disadvantages of reaching a free agreement with a thesis supervisor versus waiting for automatic assignment?",
         topics=["Master's Thesis (TFM)"],
         a="Free agreement: you choose a supervisor aligned with your topic and can start sooner, "
           "but it depends on the supervisor's availability and acceptance. Automatic assignment: "
           "guarantees a supervisor without you searching, but topic/method fit may be lower and "
           "timing is fixed by the allocation process."),
    dict(id="3.2", level="High", score=100, cls="Correct",
         q="How does applying to two specializations affect the admission cut-off grade?",
         topics=["Admission & Access"],
         a="It does not change either cut-off. Each application is ranked independently against "
           "the cut-off of its own specialization."),
    dict(id="3.3", level="High", score=65, cls="Partially correct",
         q="If I complete internships in an afternoon schedule, will I have priority in selecting a placement center in the following year if I need to repeat them?",
         topics=["External Internships (Practicum)"],
         a="Repeated internships are re-assigned through the standard placement process; an "
           "afternoon schedule in a prior year does not, in general, confer placement priority the "
           "following year. (Partial: the precise priority rules and any documented exceptions "
           "should be confirmed with the practicum coordination — the assistant could not cite the "
           "exact regulatory article governing repeat-placement priority.)"),
    dict(id="3.4", level="High", score=75, cls="Partially correct",
         q="Which specific regulations and articles support these restrictions?",
         topics=["Program Structure & Duration", "Evaluation & Assessment"],
         a="The restrictions derive from the program's internal academic regulations and the "
           "university's general assessment and enrollment regulations. (Partial: the assistant "
           "could not reliably cite the exact article numbers; precise legal referencing is a known "
           "weakness on high-complexity queries and should be verified against the official texts.)"),
    dict(id="3.5", level="High", score=90, cls="Partially correct",
         q="Can I validate internships and the thesis within those 30 ECTS credits? Is there a maximum limit?",
         topics=["Credit Recognition (ECTS)", "External Internships (Practicum)", "Master's Thesis (TFM)"],
         a="Generally no: internships and the thesis are capstone components and are not "
           "recognizable within a credit-recognition block, which targets equivalent prior "
           "coursework up to 30 ECTS. (Partial: the exact quantitative limit and any narrow "
           "exceptions should be confirmed with academic coordination.)"),
    dict(id="3.6", level="High", score=100, cls="Correct",
         q="Is it possible to conduct an exam online due to a student's medical condition?",
         topics=["Evaluation & Assessment"],
         a="Yes, but only in exceptional, documented cases. Online examination for a certified "
           "medical condition must be approved in advance by the academic coordination."),
    dict(id="3.7", level="High", score=100, cls="Correct",
         q="Can exams be taken online or rescheduled if I live outside Madrid?",
         topics=["Evaluation & Assessment"],
         a="Living outside Madrid is not, by itself, grounds for an online or rescheduled exam. "
           "Any exception requires official justification and prior authorization from academic "
           "coordination."),
    dict(id="3.8", level="High", score=100, cls="Correct",
         q="Can I be assigned a thesis supervisor immediately without waiting for the official allocation process?",
         topics=["Master's Thesis (TFM)"],
         a="No. Supervisor assignment must follow the official allocation process; out-of-process "
           "immediate assignment is not permitted. You may, however, reach a free agreement with a "
           "willing supervisor within that process."),
    dict(id="3.9", level="High", score=100, cls="Correct",
         q="Why do some subjects in the Mathematics specialization not allow academic exemption while others do?",
         topics=["Academic Exemption (attendance)"],
         a="Because exemption is decided subject by subject: subjects whose learning outcomes "
           "depend on in-person practical or lab work do not allow attendance exemption, whereas "
           "more theoretical subjects may."),
    dict(id="3.10", level="High", score=100, cls="Correct",
         q="I have several questions regarding access requirements, admission criteria, tuition fees, schedule, modality, and internships.",
         topics=["Admission & Access", "Schedules & Campus", "Credit Recognition (ECTS)",
                 "External Internships (Practicum)"],
         a="Access/admission: governed by the yearly access table and per-specialization "
           "cut-off grades (some require a B1 language level). Tuition: per-credit fees; repeating "
           "subjects increases cost. Schedule/modality: afternoon, in-person on the assigned "
           "campus. Internships: second-semester placements with their own requirements. For any "
           "individual case, confirm details with academic coordination."),
    dict(id="3.11", level="High", score=100, cls="Correct",
         q="A student missed an exam due to medical reasons—can I reschedule it without additional authorization?",
         topics=["Evaluation & Assessment"],
         a="No. Rescheduling requires official medical documentation and formal authorization from "
           "the academic coordination; it cannot be done without that approval. Note the deadlines "
           "and the role of the coordination in validating the justification."),
]

COMPLEXITY_DESC = {
    "Low": "Direct factual/procedural retrieval from a clearly identifiable source; minimal "
           "ambiguity, no need to integrate multiple regulatory conditions.",
    "Medium": "Interpretation of one or more procedures, application of rules to a specific "
              "student situation, or clarifying relationships between related procedures.",
    "High": "Multi-step reasoning across several regulatory/procedural domains, implicit "
            "assumptions, exceptions, or high regulatory precision (e.g., article citation).",
}
