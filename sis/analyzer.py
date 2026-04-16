"""
analyzer.py — AI contract analysis logic.
Completely decoupled from UI so it can be reused or tested independently.
"""

import json
import io
import pdfplumber
import google.generativeai as genai


# ── Prompt ────────────────────────────────────────────────────────────────────

_SYSTEM_PROMPT = """You are a senior contract lawyer specializing in risk analysis for SMEs in Kazakhstan and Central Asia.

Analyze the contract and return ONLY a valid JSON object — no markdown, no preamble — with this structure:

{
  "contract_type": "E.g. Service Agreement, NDA, Lease, Employment Contract",
  "overall_risk": "High" | "Medium" | "Low",
  "overall_summary": "3 sentences max. Plain English. What is this contract, and what are the main dangers for the signing party?",
  "clauses": [
    {
      "clause_title": "Short name, e.g. Auto-Renewal, Liability Cap, Non-Compete",
      "risk_level": "High" | "Medium" | "Low",
      "original_text": "Verbatim excerpt from the contract. Max 200 characters.",
      "plain_explanation": "What does this clause actually mean, and why is it dangerous? Write for a non-lawyer.",
      "recommendation": "Exactly what to negotiate, add, or remove. Be specific and actionable."
    }
  ]
}

Rules:
- Find between 5 and 10 clauses. Prioritize the most dangerous ones.
- Focus on: liability, indemnification, IP ownership, auto-renewal, termination asymmetry, payment penalties, non-compete/non-solicit, data sharing, dispute resolution jurisdiction.
- If the document is NOT a contract, set overall_risk to "Low", clauses to [], and explain in overall_summary.
- Return ONLY the JSON object. Nothing else."""


# ── PDF Extraction ────────────────────────────────────────────────────────────

def extract_text(source) -> str:
    """
    Extract plain text from a PDF file-like object or a raw string.
    Returns the extracted text, or raises ValueError if empty.
    """
    if isinstance(source, str):
        text = source.strip()
    else:
        # Assume file-like object (PDF)
        raw_bytes = source.read() if hasattr(source, "read") else source
        with pdfplumber.open(io.BytesIO(raw_bytes)) as pdf:
            pages = [p.extract_text() or "" for p in pdf.pages]
        text = "\n".join(pages).strip()

    if not text:
        raise ValueError("Could not extract any text. The file may be a scanned/image PDF.")

    return text


# ── Gemini Analysis ───────────────────────────────────────────────────────────

def build_model(api_key: str) -> genai.GenerativeModel:
    genai.configure(api_key=api_key)
    return genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        generation_config=genai.GenerationConfig(
            response_mime_type="application/json",
            temperature=0.1,
        ),
    )


def analyze(api_key: str, contract_text: str) -> dict:
    """
    Send contract text to Gemini and return a parsed result dict.
    Raises on API errors or JSON parse failure.
    """
    model = build_model(api_key)

    # Truncate to ~30k chars — well within Gemini 2.5 Flash's context window
    truncated = contract_text[:30_000]
    if len(contract_text) > 30_000:
        truncated += "\n\n[Document truncated for analysis]"

    prompt = f"{_SYSTEM_PROMPT}\n\nCONTRACT TEXT:\n\n{truncated}"
    response = model.generate_content(prompt)

    raw = response.text.strip()

    # Defensive: strip markdown fences if model ignores the mime type instruction
    if raw.startswith("```"):
        parts = raw.split("```")
        raw = parts[1] if len(parts) > 1 else parts[0]
        if raw.startswith("json\n"):
            raw = raw[5:]
    raw = raw.strip()

    result = json.loads(raw)

    # Validate required keys
    required = {"contract_type", "overall_risk", "overall_summary", "clauses"}
    if not required.issubset(result.keys()):
        raise ValueError(f"AI response missing keys: {required - result.keys()}")

    return result


# ── Report Generation ─────────────────────────────────────────────────────────

def to_html_report(result: dict, filename: str = "contract") -> str:
    """Generate a self-contained HTML report from analysis results."""
    risk_colors = {"High": "#ff6b6b", "Medium": "#ffd93d", "Low": "#6bcb77"}
    clauses_html = ""
    for c in result.get("clauses", []):
        color = risk_colors.get(c.get("risk_level", "Low"), "#aaa")
        clauses_html += f"""
        <div class="clause" style="border-left:4px solid {color}">
          <div class="clause-header">
            <span class="clause-title">{c.get('clause_title','')}</span>
            <span class="badge" style="background:{color}20;color:{color}">{c.get('risk_level','')}</span>
          </div>
          <blockquote>{c.get('original_text','')}</blockquote>
          <p><strong>What it means:</strong> {c.get('plain_explanation','')}</p>
          <p class="rec"><strong>✅ Recommendation:</strong> {c.get('recommendation','')}</p>
        </div>"""

    overall_color = risk_colors.get(result.get("overall_risk", "Low"), "#aaa")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>LexAI Contract Report — {filename}</title>
<style>
  body {{ font-family: 'Segoe UI', sans-serif; background:#0d1117; color:#e8e0d0; margin:0; padding:2rem; }}
  h1 {{ color:#c9a84c; font-size:2rem; margin-bottom:0.2rem; }}
  .meta {{ color:#7a8a9a; font-size:0.9rem; margin-bottom:2rem; }}
  .summary {{ background:#161b22; border-left:4px solid #c9a84c; padding:1rem 1.5rem; border-radius:6px; margin-bottom:2rem; line-height:1.7; }}
  .badges {{ display:flex; gap:1rem; margin-bottom:2rem; flex-wrap:wrap; }}
  .metric {{ background:#161b22; border:1px solid #21262d; border-radius:8px; padding:1rem 1.5rem; text-align:center; min-width:120px; }}
  .metric-label {{ font-size:0.75rem; color:#7a8a9a; text-transform:uppercase; letter-spacing:.1em; }}
  .metric-value {{ font-size:1.6rem; font-weight:700; margin-top:4px; }}
  .clause {{ background:#161b22; border-radius:8px; padding:1.2rem 1.5rem; margin-bottom:1rem; border:1px solid #21262d; }}
  .clause-header {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:.8rem; }}
  .clause-title {{ font-size:1rem; font-weight:600; }}
  .badge {{ font-size:0.75rem; padding:2px 10px; border-radius:20px; font-weight:600; }}
  blockquote {{ background:#0d1117; border:1px solid #21262d; border-radius:4px; padding:.7rem 1rem; font-style:italic; color:#7a8a9a; margin:.8rem 0; font-size:.9rem; }}
  p {{ line-height:1.6; margin:.5rem 0; font-size:.95rem; }}
  .rec {{ color:#6bcb77; }}
  footer {{ margin-top:3rem; color:#555; font-size:.8rem; text-align:center; }}
</style>
</head>
<body>
<h1>⚖️ LexAI Contract Analysis</h1>
<div class="meta">Contract type: <strong>{result.get('contract_type','Unknown')}</strong></div>
<div class="badges">
  <div class="metric">
    <div class="metric-label">Overall Risk</div>
    <div class="metric-value" style="color:{overall_color}">{result.get('overall_risk','')}</div>
  </div>
  <div class="metric">
    <div class="metric-label">Clauses Flagged</div>
    <div class="metric-value">{len(result.get('clauses',[]))}</div>
  </div>
  <div class="metric">
    <div class="metric-label">High Risk</div>
    <div class="metric-value" style="color:#ff6b6b">{sum(1 for c in result.get('clauses',[]) if c.get('risk_level')=='High')}</div>
  </div>
</div>
<div class="summary"><strong>Summary:</strong> {result.get('overall_summary','')}</div>
<h2>Flagged Clauses</h2>
{clauses_html}
<footer>Generated by LexAI · AI-assisted analysis only · Not legal advice</footer>
</body>
</html>"""
