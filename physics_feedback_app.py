"""
NCEA Level 2 Physics - Practical Report Feedback Tool
Run with: streamlit run physics_feedback_app.py
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv
import streamlit as st
from docx import Document

# --- Config ---
MODEL_NAME = "gemini-2.5-flash-lite"

# --- Page setup ---
st.set_page_config(
    page_title="NCEA Physics Report Feedback",
    page_icon="🔬",
    layout="wide",
)

# --- Title and description ---
st.title("🔬 NCEA Physics Practical Report Feedback")
st.markdown(
    "Get **Excellence-level feedback** on your NCEA Level 2 Physics practical report. "
    "Focuses on the Discussion section — where Excellence is won or lost."
)

with st.expander("ℹ️  How to use this tool"):
    st.markdown(
        """
**Steps:**
1. **Your report** (left): paste or upload your full Physics practical report.
2. **Practical brief** (right, optional): paste the task / investigation question your teacher set — gives more context.
3. Hit **Get Feedback** and wait a few seconds.

**Where this focuses:** the Discussion section. That's where Excellence is decided — comprehensive analysis, linking findings to physics principles, evaluating validity, error analysis, justified improvements.

**You'll get:**
- **Strengths** — what's working
- **Discussion deep-dive** — multi-step reasoning, physics theory, error analysis
- **Specific improvements** — concrete rewrites
- **Predicted NCEA grade** — starting point, not ceiling
"""
    )

# --- API key check ---
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    st.error("No GEMINI_API_KEY found. Set it in your .env file or Streamlit secrets.")
    st.stop()
genai.configure(api_key=api_key)


# --- Helper: read uploaded file ---
def read_uploaded_file(uploaded_file):
    """Read content from a .txt or .docx file."""
    if uploaded_file.name.lower().endswith(".docx"):
        doc = Document(uploaded_file)
        return "\n".join(p.text for p in doc.paragraphs)
    return uploaded_file.getvalue().decode("utf-8")


# --- Input area ---
col1, col2 = st.columns(2)

col1, col2 = st.columns(2)

with col1:
    st.subheader("Practical Brief (optional)")
    brief_file = st.file_uploader(
        "Upload .txt or .docx",
        type=["txt", "docx"],
        key="brief_upload",
    )
    brief_text_area = st.text_area(
        "Or paste here",
        height=300,
        key="brief_text",
        placeholder="Paste the task / question your teacher set (optional but helps grade accuracy)...",
    )
    brief = read_uploaded_file(brief_file) if brief_file else brief_text_area

with col2:
    st.subheader("Your Practical Report")
    report_file = st.file_uploader(
        "Upload .txt or .docx",
        type=["txt", "docx"],
        key="report_upload",
    )
    report_text_area = st.text_area(
        "Or paste here",
        height=300,
        key="report_text",
        placeholder="Paste your full practical report — Aim, Method, Results, Discussion, Conclusion...",
    )
    report = read_uploaded_file(report_file) if report_file else report_text_area

with col2:
    st.subheader("Practical Brief (optional)")
    brief_file = st.file_uploader(
        "Upload .txt or .docx",
        type=["txt", "docx"],
        key="brief_upload",
    )
    brief_text_area = st.text_area(
        "Or paste here",
        height=300,
        key="brief_text",
        placeholder="Paste the task / question your teacher set (optional but helps grade accuracy)...",
    )
    brief = read_uploaded_file(brief_file) if brief_file else brief_text_area

# --- Generate feedback ---
if st.button("Get Feedback", type="primary", use_container_width=True):
    if not report.strip():
        st.warning("Please provide your practical report (paste or upload).")
    else:
        has_brief = bool(brief.strip())
        with st.spinner("Asking Gemini for feedback..."):
            brief_section = f"\n--- PRACTICAL BRIEF (what you were investigating) ---\n{brief}\n" if has_brief else ""

            prompt = f"""You are an experienced NCEA Level 2 Physics teacher in New Zealand marking a practical investigation report (similar to AS91171).

You will be given the student's PRACTICAL REPORT{" and the PRACTICAL BRIEF they were responding to" if has_brief else ""}.

KEY PRINCIPLE: NCEA Physics Excellence in practical reports is won primarily in the DISCUSSION section. Excellence requires:
- Multi-step reasoning chains, not just observations
- Findings explicitly linked back to relevant physics principles/theory
- Comprehensive evaluation of validity and reliability (with justification, not just statement)
- Quantitative analysis of uncertainty/error and its IMPACT on results
- Justified improvements (why would those changes help?)

Refer to the student as "you" in your feedback.

Your feedback must have EXACTLY these four sections, in this order:

## STRENGTHS
What's working well. Be specific. Note 2-3 concrete strengths across the report.

## DISCUSSION DEEP-DIVE
Critically analyse the Discussion section:
- Are findings linked back to physics theory/principles? Cite specifically.
- Are there multi-step reasoning chains, or just single-step claims?
- Is validity/reliability evaluated with justification, or just stated?
- Are sources of error explained with their actual impact on results?
- Are improvements justified (not just suggested)?

Quote phrases from your discussion that show what's working AND what's missing.

## SPECIFIC IMPROVEMENTS
3-5 concrete, actionable rewrites you can do tonight. Each should reference a specific sentence/section and show what to change. Prioritise Discussion improvements first.

## PREDICTED NCEA GRADE
One of: Not Achieved / Achieved / Merit / Excellence
Then 1-2 sentences explaining the prediction.
{"Note: prediction assumes the report broadly addressed the practical brief above." if has_brief else "Note: prediction is tentative without the practical brief — provide it for a more accurate grade."}

--- STUDENT REPORT ---
{report}
{brief_section}

Now write the feedback."""

            model = genai.GenerativeModel(MODEL_NAME)
            response = model.generate_content(prompt)

        st.divider()
        st.markdown(response.text)

        st.download_button(
            label="📥 Download feedback as .txt",
            data=response.text,
            file_name="physics_feedback.txt",
            mime="text/plain",
        )