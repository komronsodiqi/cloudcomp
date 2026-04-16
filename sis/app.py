"""
app.py — LexAI Contract Analyzer v4
Premium design via CSS transforms on native Streamlit components.
No HTML injection in loops = no crashes.
"""

import streamlit as st
import json
import google.api_core.exceptions as gexc
from analyzer import extract_text, analyze, to_html_report

st.set_page_config(
    page_title="LexAI — Contract Analyzer",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Premium CSS — transforms native Streamlit components, no loop-HTML ─────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Base ── */
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
#MainMenu, footer, header  { visibility: hidden; }
.stApp { background: #080c10; color: #ccc5b5; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #04070a !important;
    border-right: 1px solid #12191f;
}
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] li { color: #5a6878 !important; font-size: 0.85rem; }
section[data-testid="stSidebar"] a  { color: #c9a84c !important; }
section[data-testid="stSidebar"] .stTextInput input {
    background: #080c10 !important; border: 1px solid #1a2330 !important;
    color: #ccc5b5 !important; border-radius: 6px !important;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] { background: transparent; gap: 4px; border-bottom: 1px solid #12191f; }
.stTabs [data-baseweb="tab"] {
    background: transparent; color: #5a6878;
    font-size: 0.85rem; padding: 0.5rem 1.2rem;
    border-radius: 6px 6px 0 0; border: none;
}
.stTabs [aria-selected="true"] { background: #0d1420 !important; color: #c9a84c !important; }
.stTabs [data-baseweb="tab-highlight"] { background: #c9a84c !important; height: 2px; }
.stTabs [data-baseweb="tab-panel"] { background: #0d1420; border-radius: 0 8px 8px 8px; padding: 1.2rem; border: 1px solid #12191f; border-top: none; }

/* ── File uploader ── */
[data-testid="stFileUploader"] {
    background: #080c10; border: 1.5px dashed #1a2330; border-radius: 8px; padding: 0.5rem;
}
[data-testid="stFileUploaderDropzone"] { background: transparent; }
[data-testid="stFileUploaderDropzone"]:hover { border-color: #c9a84c55; }

/* ── Text area ── */
.stTextArea textarea {
    background: #080c10 !important; border: 1px solid #1a2330 !important;
    color: #ccc5b5 !important; border-radius: 8px !important; font-family: 'DM Sans', sans-serif !important;
}

/* ── Primary button ── */
.stButton > button[kind="primary"] {
    background: #c9a84c !important; color: #04070a !important;
    border: none !important; border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important; font-weight: 600 !important;
    font-size: 1rem !important; padding: 0.7rem 1.5rem !important;
    letter-spacing: 0.04em; transition: all 0.15s !important;
}
.stButton > button[kind="primary"]:hover {
    background: #ddb95a !important; transform: translateY(-1px);
    box-shadow: 0 6px 20px #c9a84c30 !important;
}
.stButton > button:disabled { background: #12191f !important; color: #2a3440 !important; }

/* ── Download buttons ── */
.stDownloadButton > button {
    background: transparent !important; border: 1px solid #1a2330 !important;
    color: #c9a84c !important; border-radius: 8px !important;
    font-family: 'DM Sans', sans-serif !important; font-weight: 500 !important;
    font-size: 0.88rem !important; transition: all 0.15s !important;
}
.stDownloadButton > button:hover { background: #c9a84c10 !important; border-color: #c9a84c66 !important; }

/* ── Metrics ── */
[data-testid="stMetricValue"]   { color: #ccc5b5 !important; font-size: 1.4rem !important; font-weight: 600; }
[data-testid="stMetricLabel"]   { color: #5a6878 !important; font-size: 0.72rem !important; text-transform: uppercase; letter-spacing: 0.1em; }
[data-testid="stMetric"]        { background: #0d1420; border: 1px solid #12191f; border-radius: 10px; padding: 1rem 1.2rem; }

/* ── Alerts ── */
.stAlert { border-radius: 8px !important; border: none !important; }
[data-testid="stInfo"]    { background: #0d1420 !important; border-left: 3px solid #4a7fa5 !important; color: #8aacca !important; }
[data-testid="stSuccess"] { background: #0a1a10 !important; border-left: 3px solid #4a9a5a !important; color: #7acc8a !important; }
[data-testid="stError"]   { background: #1a0d0d !important; border-left: 3px solid #c05050 !important; color: #e08080 !important; }
[data-testid="stWarning"] { background: #1a1505 !important; border-left: 3px solid #b08a20 !important; color: #c9a84c !important; }

/* ── Expanders — this is the magic: turns them into premium clause cards ── */
[data-testid="stExpander"] {
    background: #0d1420 !important; border: 1px solid #12191f !important;
    border-radius: 10px !important; margin-bottom: 0.6rem !important;
    overflow: hidden !important;
}
[data-testid="stExpander"]:hover { border-color: #1e2d3d !important; }
[data-testid="stExpanderToggleIcon"] { color: #5a6878 !important; }
summary { padding: 0.9rem 1.2rem !important; cursor: pointer; }
summary:hover { background: #121e2c !important; }
summary p { font-weight: 500 !important; color: #ccc5b5 !important; font-size: 0.95rem !important; margin: 0 !important; }
[data-testid="stExpanderDetails"] { border-top: 1px solid #12191f; padding: 1rem 1.2rem !important; }

/* ── Code blocks ── */
[data-testid="stCode"] { background: #04070a !important; border: 1px solid #12191f; border-radius: 6px; }
[data-testid="stCode"] code { font-size: 0.82rem !important; color: #8a9aaa !important; font-style: italic; }

/* ── Divider ── */
hr { border-color: #12191f !important; margin: 1.5rem 0 !important; }

/* ── Caption ── */
.stCaptionContainer p { color: #3a4a5a !important; font-size: 0.78rem !important; }
</style>
""", unsafe_allow_html=True)

# ── Constants ─────────────────────────────────────────────────────────────────
RISK_EMOJI = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
RISK_ORDER  = {"High": 0, "Medium": 1, "Low": 2}

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚖️ LexAI")
    st.caption("AI Contract Risk Analyzer")
    st.divider()

    st.markdown("**Gemini API Key**")
    st.caption("Free at [aistudio.google.com](https://aistudio.google.com/apikey) · no card needed")
    key_input = st.text_input("key", type="password", placeholder="AIza...", label_visibility="collapsed")
    if key_input:
        st.session_state["api_key"] = key_input
        st.success("Key saved for this session")

    st.divider()
    st.markdown("**How to use**")
    st.markdown("""
1. Get free Gemini key above
2. Upload PDF or paste text
3. Click **Analyze**
4. Review flagged clauses
5. Download your report
""")
    st.divider()
    st.caption("For informational purposes only. Not legal advice. Consult a qualified lawyer before signing.")

# ── Logo (minimal HTML, only once, not in a loop) ─────────────────────────────
st.markdown("""
<div style="padding:0.5rem 0 1rem 0; border-bottom:1px solid #12191f; margin-bottom:1.5rem">
  <div style="font-family:'Cormorant Garamond',serif; font-size:3.2rem; font-weight:700; color:#c9a84c; line-height:1">LexAI</div>
  <div style="color:#3a4a5a; font-size:0.75rem; letter-spacing:0.14em; text-transform:uppercase; margin-top:0.35rem">
    AI Contract Risk Analyzer &nbsp;·&nbsp; Gemini 2.5 Flash &nbsp;·&nbsp; Free
  </div>
</div>
""", unsafe_allow_html=True)

# ── Upload ────────────────────────────────────────────────────────────────────
st.subheader("Upload Contract")

tab_pdf, tab_text = st.tabs(["  📄  PDF Upload  ", "  📝  Paste Text  "])
contract_text = ""

with tab_pdf:
    uploaded = st.file_uploader("PDF", type=["pdf"], label_visibility="collapsed")
    if uploaded:
        with st.spinner("Extracting text from PDF…"):
            try:
                contract_text = extract_text(uploaded)
                c1, c2 = st.columns(2)
                c1.success(f"✅ {uploaded.name}")
                c2.info(f"📊 {len(contract_text):,} characters extracted")
                with st.expander("Preview extracted text"):
                    st.text(contract_text[:2000] + ("…" if len(contract_text) > 2000 else ""))
            except ValueError as e:
                st.error(str(e))

with tab_text:
    pasted = st.text_area(
        "text", height=240, label_visibility="collapsed",
        placeholder="Paste the full text of your contract here…"
    )
    if pasted.strip():
        contract_text = pasted.strip()
        st.caption(f"📊 {len(contract_text):,} characters ready for analysis")

# ── Analyze ───────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
api_key = st.session_state.get("api_key", "").strip()
can_run = bool(contract_text and api_key)

if st.button("🔍  Analyze Contract", type="primary", disabled=not can_run, use_container_width=True):
    with st.spinner("Gemini 2.5 Flash is reading your contract…  (10–30 seconds)"):
        try:
            result = analyze(api_key, contract_text)
            st.session_state["result"] = result
            st.session_state.pop("error", None)
        except gexc.InvalidArgument:
            st.session_state["error"] = "❌ Invalid API key. Double-check the key in your sidebar."
        except gexc.ResourceExhausted:
            st.session_state["error"] = "⏳ Rate limit hit. Wait 60 seconds (free tier: 10 req/min)."
        except gexc.PermissionDenied:
            st.session_state["error"] = "❌ Permission denied. Make sure Gemini API is enabled in your project."
        except json.JSONDecodeError:
            st.session_state["error"] = "⚠️ AI returned an unexpected format. Please try again."
        except Exception as e:
            st.session_state["error"] = f"Unexpected error: {e}"

if "error" in st.session_state:
    st.error(st.session_state["error"])

if not api_key:
    st.info("🔑  Enter your free Gemini API key in the sidebar to begin.")
elif not contract_text:
    st.info("📄  Upload a PDF or paste contract text above.")

# ── Results ───────────────────────────────────────────────────────────────────
if "result" not in st.session_state:
    st.stop()

result  = st.session_state["result"]
clauses = result.get("clauses", [])
overall = result.get("overall_risk", "Low")
high    = sum(1 for c in clauses if c.get("risk_level") == "High")
med     = sum(1 for c in clauses if c.get("risk_level") == "Medium")
low_c   = sum(1 for c in clauses if c.get("risk_level") == "Low")

st.divider()

# Title + contract type badge
st.markdown(f"""
<div style="display:flex; align-items:center; gap:1rem; margin-bottom:1.2rem">
  <div style="font-family:'Cormorant Garamond',serif; font-size:1.6rem; font-weight:600; color:#c9a84c">Analysis Report</div>
  <div style="background:#0d1420; border:1px solid #1a2330; border-radius:20px; padding:3px 14px; font-size:0.78rem; color:#5a6878">
    {result.get('contract_type','Unknown')}
  </div>
</div>
""", unsafe_allow_html=True)

# Risk score banner
risk_colors = {"High": "#ff6b6b", "Medium": "#ffd93d", "Low": "#6bcb77"}
rc = risk_colors.get(overall, "#aaa")
st.markdown(f"""
<div style="background:#0d1420; border:1px solid #1a2330; border-left:4px solid {rc};
     border-radius:10px; padding:1.1rem 1.5rem; margin-bottom:1.2rem; display:flex; align-items:center; gap:1.5rem">
  <div>
    <div style="font-size:0.7rem; color:#5a6878; text-transform:uppercase; letter-spacing:.1em">Overall Risk</div>
    <div style="font-family:'Cormorant Garamond',serif; font-size:2rem; font-weight:700; color:{rc}; line-height:1.1">
      {RISK_EMOJI.get(overall,'')} {overall}
    </div>
  </div>
  <div style="flex:1; color:#8a9aaa; font-size:0.92rem; line-height:1.65; border-left:1px solid #1a2330; padding-left:1.5rem">
    {result.get('overall_summary','')}
  </div>
</div>
""", unsafe_allow_html=True)

# Metrics
c1, c2, c3, c4 = st.columns(4)
c1.metric("Clauses Flagged", len(clauses))
c2.metric("🔴 High Risk",    high)
c3.metric("🟡 Medium Risk",  med)
c4.metric("🟢 Low Risk",     low_c)

# Downloads
st.markdown("<br>", unsafe_allow_html=True)
d1, d2 = st.columns(2)
with d1:
    st.download_button("⬇️  Download HTML Report", data=to_html_report(result),
                       file_name="lexai_report.html", mime="text/html", use_container_width=True)
with d2:
    st.download_button("⬇️  Download JSON Data",
                       data=json.dumps(result, indent=2, ensure_ascii=False),
                       file_name="lexai_report.json", mime="application/json", use_container_width=True)

# ── Clauses — native st.expander with CSS styling, zero loop HTML ─────────────
if not clauses:
    st.info("No risky clauses were identified in this document.")
    st.stop()

st.divider()
st.markdown(f"""
<div style="font-family:'Cormorant Garamond',serif; font-size:1.6rem; font-weight:600; color:#c9a84c; margin-bottom:0.3rem">
  Flagged Clauses
</div>
<div style="color:#3a4a5a; font-size:0.78rem; letter-spacing:0.06em; margin-bottom:1rem">
  {len(clauses)} clauses identified &nbsp;·&nbsp; sorted by risk level &nbsp;·&nbsp; high-risk clauses expanded by default
</div>
""", unsafe_allow_html=True)

sorted_clauses = sorted(clauses, key=lambda c: RISK_ORDER.get(c.get("risk_level", "Low"), 3))

for clause in sorted_clauses:
    lvl   = clause.get("risk_level", "Low")
    title = clause.get("clause_title", "Unnamed Clause")
    color = risk_colors.get(lvl, "#aaa")

    with st.expander(f"{RISK_EMOJI.get(lvl,'⚪')}  {title}  —  {lvl} Risk", expanded=(lvl == "High")):
        # Colored risk indicator strip using a single markdown line (not in a loop pattern that crashes)
        st.markdown(f"<div style='height:3px;background:{color};border-radius:2px;margin-bottom:0.8rem'></div>", unsafe_allow_html=True)
        st.markdown("**Original clause text**")
        st.code(clause.get("original_text", ""), language=None)
        st.markdown("**What this means for your business**")
        st.write(clause.get("plain_explanation", ""))
        st.success(f"✅  **Recommendation:** {clause.get('recommendation', '')}")
