# 🔬 NCEA Physics Practical Report Feedback Tool

> AI-powered Excellence-level feedback on NCEA Level 2 Physics practical reports — focused on the Discussion section, where Excellence is won or lost.

🚀 **[Live demo](https://ncea-physics-feedback.streamlit.app/)** — try it now

<img width="945" height="434" alt="image" src="https://github.com/user-attachments/assets/95449339-9bac-465b-b5b2-71ef8fc7a9b4" />


## What it does

Paste your full NCEA Physics practical report (and optionally the practical brief you were given). The tool sends it to Google's Gemini AI with a prompt tuned for **NCEA Level 2 Physics Excellence criteria** (similar to AS91171), with particular focus on what separates Merit from Excellence:

- Multi-step reasoning chains linking findings to physics theory
- Evaluation of validity and reliability **with justification**
- Quantitative analysis of error and its actual impact on results
- Justified improvements (not just suggested)

You'll get structured feedback in 4 sections:

- **Strengths** — what's working across the report
- **Discussion deep-dive** — the section where Excellence is decided, critically analysed
- **Specific improvements** — concrete rewrites you can do tonight
- **Predicted NCEA grade** — Not Achieved / Achieved / Merit / Excellence

## How to use

1. Open the [live app](https://ncea-physics-feedback.streamlit.app/)
2. (Optional) Paste or upload your practical brief on the left
3. Paste or upload your full practical report on the right
4. Click **Get Feedback**
5. Read the feedback, rewrite your Discussion, run it again

Providing the practical brief makes the grade prediction more accurate, but isn't required.

## Tech stack

- **Python** — core language
- **Streamlit** — web UI
- **Google Gemini API** (`gemini-2.5-flash-lite`) — the AI engine
- **python-dotenv** — secret management
- **python-docx** — `.docx` file upload support

## Run it yourself

```bash
git clone https://github.com/Eru-ai/physics-feedback.git
cd physics-feedback
python -m venv .venv
.\.venv\Scripts\Activate.ps1     # Windows
# source .venv/bin/activate       # Mac/Linux
pip install -r requirements.txt
echo "GEMINI_API_KEY=your_key_here" > .env
streamlit run physics_feedback_app.py
```

Get a free Gemini API key from [aistudio.google.com](https://aistudio.google.com).

## About

Built by [Eru Kawakami](https://github.com/Eru-ai), 16, NCEA Level 2 student in New Zealand. Second deployed AI tool — built in one session after shipping an NCEA English version the day before.

Follow the journey: [@erukawa_ai](https://x.com/erukawa_ai)
