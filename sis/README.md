# ⚖️ LexAI — Contract Risk Analyzer
**Free · No credit card · Powered by Google Gemini 2.5 Flash**

---

## Setup (3 steps)

**1. Install**
```bash
pip install -r requirements.txt
```

**2. Get your free API key**  
→ Go to **https://aistudio.google.com/apikey**  
→ Sign in with Google → Click **Create API Key** → Copy it  
No credit card. No billing.

**3. Run**
```bash
streamlit run app.py
```
Opens at `http://localhost:8501`

---

## Generate the sample contract PDF (for testing)
```bash
python generate_sample.py
```
This creates `sample_contract.pdf` — a realistic but fictional service agreement loaded with 12 risky clauses. Upload it in the app to see the full analysis.

---

## Project structure

```
lexai/
├── app.py               # Streamlit UI
├── analyzer.py          # AI logic (Gemini API, PDF extraction, report generation)
├── generate_sample.py   # Creates sample_contract.pdf for testing
├── requirements.txt
└── README.md
```

## What it does

- Uploads PDF contracts or accepts pasted text
- Sends to Gemini 2.5 Flash with a legal expert system prompt
- Returns structured JSON: risk level per clause, plain-English explanation, negotiation recommendation
- Displays a risk dashboard with color-coded clause cards
- Exports a self-contained HTML report + raw JSON

## Disclaimer

Informational purposes only. Not legal advice.
