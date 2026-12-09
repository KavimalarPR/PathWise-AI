"""
PathWise AI — Personalized AI Learning Roadmap Generator
Powered by IBM watsonx.ai / IBM Granite
"""

import re

import pandas as pd
import streamlit as st

# ═══════════════════════════════════════════════════════════════════════════
# PAGE CONFIG  –  must be the very first Streamlit call
# ═══════════════════════════════════════════════════════════════════════════
st.set_page_config(
    page_title="PathWise AI",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ═══════════════════════════════════════════════════════════════════════════
# DESIGN SYSTEM  –  Premium Light SaaS Dashboard
# ═══════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
/* ── Google Font: Inter ─────────────────────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* ── Colour tokens ──────────────────────────────────────────────────────── */
:root {
    --bg:           #F5F7FB;
    --white:        #FFFFFF;
    --border:       #E2E8F0;
    --text:         #18243A;
    --text2:        #526078;
    --text3:        #8898AA;
    --accent:       #3978E8;
    --accent-dark:  #2860C8;
    --accent-light: #EAF0FA;
    --teal:         #0F9D8A;
    --teal-light:   #E6F5F3;
    --success:      #16865C;
    --success-bg:   #E9F7F1;
    --warning:      #D99A28;
    --warning-bg:   #FEF3DC;
    --error:        #D94848;
    --error-bg:     #FDEAEA;
    --shadow:       0 1px 4px rgba(24,36,58,0.08);
    --shadow-md:    0 4px 16px rgba(24,36,58,0.10);
}

/* ── App shell ──────────────────────────────────────────────────────────── */
html, body,
[data-testid="stApp"],
[data-testid="stAppViewContainer"],
.stApp,
[data-testid="stMain"],
.main,
.main > div,
.block-container {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif !important;
}

/* Remove default Streamlit top padding / toolbar gap */
[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stToolbar"] { display: none !important; }
.block-container {
    padding-top: 2rem !important;
    padding-bottom: 2rem !important;
    max-width: 1140px !important;
}

/* ── Sidebar ────────────────────────────────────────────────────────────── */
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div,
[data-testid="stSidebarContent"] {
    background-color: var(--white) !important;
    border-right: 1px solid var(--border) !important;
}
section[data-testid="stSidebar"] {
    background-color: var(--white) !important;
}

/* Sidebar text – do NOT target bare div/span: those selectors override
   Streamlit's internal sidebar layout and collapsed-control elements */
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] .stMarkdown,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span {
    color: var(--text) !important;
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif !important;
}
[data-testid="stSidebar"] .stCaption,
[data-testid="stSidebar"] small { color: var(--text2) !important; }

/* ── All text defaults ──────────────────────────────────────────────────── */
h1, h2, h3, h4, h5, h6 {
    color: var(--text) !important;
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: -0.02em !important;
}
/* Narrow selectors: target content text only, not every bare div/span
   which would override Streamlit's sidebar layout and toggle internals */
p, li { color: var(--text) !important; }
.stMarkdown, [data-testid="stMarkdownContainer"] { color: var(--text) !important; }
.block-container p,
.block-container li,
.block-container span,
.block-container div:not([class*="st"]):not([data-testid]) {
    color: var(--text);
}

/* ── Form widget labels ─────────────────────────────────────────────────── */
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"],
.stTextInput label, .stTextArea label,
.stSelectbox label, .stMultiSelect label,
.stNumberInput label {
    color: var(--text) !important;
    font-weight: 600 !important;
    font-size: 0.875rem !important;
    letter-spacing: 0.01em !important;
}
[data-testid="stCaptionContainer"] p,
[data-testid="stCaptionContainer"] {
    color: var(--text2) !important;
    font-size: 0.82rem !important;
}

/* ── Input fields ───────────────────────────────────────────────────────── */
input, textarea,
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input {
    background-color: var(--white) !important;
    color: var(--text) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 8px !important;
    font-size: 0.95rem !important;
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif !important;
    box-shadow: none !important;
}
input::placeholder, textarea::placeholder {
    color: var(--text3) !important;
    opacity: 1 !important;
}
input:focus, textarea:focus {
    border-color: var(--accent) !important;
    outline: none !important;
    box-shadow: 0 0 0 3px rgba(57,120,232,0.12) !important;
}

/* ── Selectbox / Multiselect ────────────────────────────────────────────── */
[data-testid="stSelectbox"] > div > div,
[data-testid="stMultiSelect"] > div > div {
    background-color: var(--white) !important;
    border: 1.5px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
}
[data-testid="stSelectbox"] span,
[data-testid="stMultiSelect"] span { color: var(--text) !important; }
[data-baseweb="popover"] [role="option"],
[data-baseweb="popover"] li,
[data-baseweb="menu"] li {
    background-color: var(--white) !important;
    color: var(--text) !important;
    font-size: 0.9rem !important;
}
[data-baseweb="popover"] [role="option"]:hover,
[data-baseweb="menu"] li:hover {
    background-color: var(--accent-light) !important;
    color: var(--accent) !important;
}
[data-baseweb="tag"] {
    background-color: var(--accent-light) !important;
    border-radius: 6px !important;
}
[data-baseweb="tag"] span { color: var(--accent) !important; font-weight: 600 !important; }

/* ── Buttons ────────────────────────────────────────────────────────────── */
.stButton > button {
    background-color: var(--accent) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.5rem 1.25rem !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    font-family: 'Inter', 'Segoe UI', system-ui, sans-serif !important;
    box-shadow: var(--shadow) !important;
    transition: background-color 0.18s, box-shadow 0.18s, transform 0.1s !important;
    cursor: pointer !important;
}
.stButton > button:hover {
    background-color: var(--accent-dark) !important;
    box-shadow: var(--shadow-md) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* Form submit */
.stFormSubmitButton > button {
    background: linear-gradient(135deg, var(--accent), #5590F0) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 1.5rem !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    width: 100% !important;
    letter-spacing: 0.01em !important;
    box-shadow: 0 2px 8px rgba(57,120,232,0.3) !important;
}
.stFormSubmitButton > button:hover {
    background: linear-gradient(135deg, var(--accent-dark), var(--accent)) !important;
    box-shadow: 0 4px 16px rgba(57,120,232,0.35) !important;
}

/* Download button */
[data-testid="stDownloadButton"] > button {
    background-color: var(--white) !important;
    color: var(--accent) !important;
    border: 1.5px solid var(--accent) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}
[data-testid="stDownloadButton"] > button:hover {
    background-color: var(--accent-light) !important;
}

/* ── Metric cards ───────────────────────────────────────────────────────── */
[data-testid="stMetric"] {
    background-color: var(--white) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 1.1rem 1.3rem !important;
    box-shadow: var(--shadow) !important;
}
[data-testid="stMetricLabel"] p {
    color: var(--text2) !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.06em !important;
}
[data-testid="stMetricValue"] {
    color: var(--text) !important;
    font-size: 1.7rem !important;
    font-weight: 800 !important;
}
[data-testid="stMetricDelta"] span { color: var(--success) !important; font-weight: 600 !important; }

/* ── Expanders ──────────────────────────────────────────────────────────── */
[data-testid="stExpander"] {
    background-color: var(--white) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    box-shadow: var(--shadow) !important;
    overflow: hidden !important;
}
[data-testid="stExpander"] summary {
    color: var(--text) !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1rem !important;
    background-color: var(--white) !important;
}
[data-testid="stExpander"] summary:hover { color: var(--accent) !important; }
[data-testid="stExpander"] > div > div { padding: 0.5rem 1rem 1rem !important; }

/* ── Alerts ─────────────────────────────────────────────────────────────── */
[data-testid="stAlert"] { border-radius: 8px !important; }
div[data-testid="stAlert"] p {
    color: inherit !important;
    font-weight: 500 !important;
    font-size: 0.9rem !important;
}

/* ── Progress bars ──────────────────────────────────────────────────────── */
[data-testid="stProgress"] > div {
    background-color: var(--accent-light) !important;
    border-radius: 999px !important;
    height: 10px !important;
}
[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, var(--accent), var(--teal)) !important;
    border-radius: 999px !important;
}

/* ── Dividers ───────────────────────────────────────────────────────────── */
hr { border-color: var(--border) !important; margin: 1.4rem 0 !important; }

/* ── Chat messages ──────────────────────────────────────────────────────── */
[data-testid="stChatMessage"] {
    background-color: var(--white) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 0.9rem 1.1rem !important;
    margin-bottom: 0.7rem !important;
    box-shadow: var(--shadow) !important;
}
[data-testid="stChatMessage"] p { color: var(--text) !important; font-size: 0.95rem !important; }

/* ── Checkbox ───────────────────────────────────────────────────────────── */
[data-testid="stCheckbox"] label { color: var(--text) !important; font-size: 0.9rem !important; }

/* ── Charts / DataFrames ────────────────────────────────────────────────── */
[data-testid="stDataFrame"] {
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    background: var(--white) !important;
}
[data-testid="stArrowVegaLiteChart"] { background: var(--white) !important; border-radius: 12px !important; }

/* ── Custom utility classes ─────────────────────────────────────────────── */
.pw-page-title {
    font-size: 2rem;
    font-weight: 800;
    color: var(--text);
    margin-bottom: 0.15rem;
}
.pw-page-subtitle {
    font-size: 1rem;
    color: var(--text2);
    margin-bottom: 1.2rem;
}
.pw-card {
    background-color: var(--white);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
    box-shadow: var(--shadow);
}
.pw-card-sm {
    background-color: var(--white);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.6rem;
    box-shadow: var(--shadow);
}
.pw-pill {
    display: inline-block;
    background-color: var(--accent-light);
    border: 1px solid #C5D8F8;
    border-radius: 20px;
    padding: 0.2rem 0.75rem;
    font-size: 0.8rem;
    color: var(--accent);
    font-weight: 600;
    margin: 0.15rem;
}
.pw-pill-teal {
    background-color: var(--teal-light);
    border-color: #A3D9D4;
    color: var(--teal);
}
.pw-pill-grey {
    background-color: #F1F4F9;
    border-color: var(--border);
    color: var(--text2);
}
.pw-week-active {
    background: linear-gradient(135deg, var(--accent-light), #FFFFFF);
    border-left: 4px solid var(--accent);
    border-radius: 10px;
    padding: 0.9rem 1.1rem;
    margin-bottom: 0.5rem;
}
.pw-task-row {
    background-color: var(--white);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.6rem 0.9rem;
    margin-bottom: 0.4rem;
    display: flex;
    align-items: center;
    gap: 0.75rem;
}
.pw-stat-label {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--text2);
}
.pw-nav-btn {
    background-color: var(--white) !important;
    color: var(--accent) !important;
    border: 1.5px solid var(--accent) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    box-shadow: none !important;
}
.pw-nav-btn:hover {
    background-color: var(--accent-light) !important;
    box-shadow: none !important;
    transform: none !important;
}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════
# HELPERS
# ═══════════════════════════════════════════════════════════════════════════

def _extract_weekly_tasks_from_roadmap(roadmap_text: str, weekly_hours: int) -> dict:
    """
    Parse `### Week N` sections from the generated Markdown roadmap.
    Returns {week_num: [{"task", "hours", "done", "source"}]}.
    Only adds weeks NOT already present in session_state (avoids duplicates).
    """
    if not roadmap_text:
        return {}

    sections = re.split(r"(?i)###\s+Week\s+(\d+)", roadmap_text)
    result = {}

    i = 1
    while i + 1 < len(sections):
        week_num = int(sections[i])
        content  = sections[i + 1]
        i += 2

        if week_num in st.session_state.weekly_plan:
            continue  # already populated – skip

        tasks = []
        # Prefer explicit bullet items
        bullets = re.findall(r"^[\-\*\u2022]\s+(.+)$", content, re.MULTILINE)

        # Fallback: numbered list items
        if not bullets:
            bullets = re.findall(r"^\d+\.\s+(.+)$", content, re.MULTILINE)

        # Fallback: bolded goal line
        if not bullets:
            m = re.search(r"(?i)\*\*(?:goal|objective|focus)[^:]*:\*\*\s*(.+)", content)
            if m:
                bullets = [m.group(1).strip()]

        # Fallback: first meaningful line
        if not bullets:
            for line in content.splitlines():
                line = line.strip()
                if line and not line.startswith("#") and len(line) > 15:
                    bullets = [line[:140]]
                    break

        hours_each = round(weekly_hours / max(len(bullets), 1), 1) if bullets else weekly_hours

        for b in bullets[:8]:
            clean = re.sub(r"^#+\s*", "", b).strip()           # strip heading markers
            clean = re.sub(r"\*{1,3}([^*]+)\*{1,3}", r"\1", clean).strip()
            clean = re.sub(r"`([^`]+)`", r"\1", clean).strip()
            clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean).strip()
            if len(clean) > 5:
                tasks.append({
                    "task": clean[:140],
                    "hours": hours_each,
                    "done": False,
                    "source": "roadmap",
                })

        if tasks:
            result[week_num] = tasks

    return result


def _sync_progress(week_num: int):
    """Recalculate progress_data for the given week from weekly_plan."""
    tasks = st.session_state.weekly_plan.get(week_num, [])
    st.session_state.progress_data[week_num] = {
        "completed": sum(1 for t in tasks if t["done"]),
        "total": len(tasks),
    }


def _live_totals():
    """Compute live totals directly from weekly_plan (always accurate)."""
    plan = st.session_state.weekly_plan
    total  = sum(len(tasks) for tasks in plan.values())
    done   = sum(t["done"] for tasks in plan.values() for t in tasks)
    t_hrs  = sum(t["hours"] for tasks in plan.values() for t in tasks)
    d_hrs  = sum(t["hours"] for tasks in plan.values() for t in tasks if t["done"])
    pct    = int(done / total * 100) if total else 0
    return total, done, total - done, t_hrs, d_hrs, pct


def _student_context() -> str:
    parts = []
    if st.session_state.student_name:
        parts.append(f"Student name: {st.session_state.student_name}")
    if st.session_state.student_interests:
        parts.append(f"Interests: {', '.join(st.session_state.student_interests)}")
    if st.session_state.student_skills:
        parts.append(f"Existing skills: {st.session_state.student_skills}")
    if st.session_state.student_level:
        parts.append(f"Skill level: {st.session_state.student_level}")
    return "\n".join(parts)


# ═══════════════════════════════════════════════════════════════════════════
# SESSION-STATE DEFAULTS
# ═══════════════════════════════════════════════════════════════════════════
_DEFAULTS = {
    "page":               "Home",
    "student_name":       "",
    "student_interests":  [],
    "student_skills":     "",
    "student_level":      "Beginner",
    "student_hours":      10,
    "roadmap_text":       "",
    "roadmap_generated":  False,
    "chat_history":       [],
    "weekly_plan":        {},
    "current_week":       1,
    "progress_data":      {},
    "planner_populated":  False,
}
for _k, _v in _DEFAULTS.items():
    if _k not in st.session_state:
        st.session_state[_k] = _v


# ═══════════════════════════════════════════════════════════════════════════
# SIDEBAR NAVIGATION
# ═══════════════════════════════════════════════════════════════════════════
NAV_PAGES = [
    ("Home",      "🏠", "Home"),
    ("Roadmap",   "📖", "Learning Roadmap"),
    ("Assistant", "🤖", "AI Assistant"),
    ("Planner",   "📅", "Weekly Planner"),
    ("Progress",  "📊", "Progress Tracker"),
]

with st.sidebar:
    # ── Branding ────────────────────────────────────────────────────────────
    st.markdown("""
<div style="padding: 1.2rem 0 0.6rem 0.2rem;">
  <div style="font-size:1.5rem; font-weight:800; color:#18243A; letter-spacing:-0.03em;">
    🧭 PathWise AI
  </div>
  <div style="font-size:0.82rem; color:#526078; margin-top:0.1rem; font-weight:500;">
    Your AI-powered learning companion
  </div>
</div>
""", unsafe_allow_html=True)
    st.markdown('<hr style="border-color:#E2E8F0; margin:0.5rem 0 0.8rem 0;">', unsafe_allow_html=True)

    # ── Nav items ────────────────────────────────────────────────────────────
    for key, icon, label in NAV_PAGES:
        is_active = st.session_state.page == key
        bg        = "#EAF0FA" if is_active else "transparent"
        color     = "#3978E8" if is_active else "#18243A"
        fw        = "700"     if is_active else "500"
        border_l  = "3px solid #3978E8" if is_active else "3px solid transparent"
        st.markdown(
            f'<div style="background:{bg}; border-left:{border_l}; border-radius:8px; '
            f'padding:0.55rem 0.9rem; margin-bottom:3px; cursor:pointer;">'
            f'<span style="font-size:0.95rem; font-weight:{fw}; color:{color};">'
            f'{icon}&nbsp;&nbsp;{label}</span></div>',
            unsafe_allow_html=True,
        )
        if st.button(label, key=f"nav_{key}", use_container_width=True,
                     help=f"Go to {label}"):
            st.session_state.page = key
            st.rerun()

    st.markdown('<hr style="border-color:#E2E8F0; margin:0.8rem 0;">', unsafe_allow_html=True)

    # ── IBM status ───────────────────────────────────────────────────────────
    st.markdown('<div style="font-size:0.78rem; font-weight:700; color:#526078; text-transform:uppercase; letter-spacing:0.05em; margin-bottom:0.5rem;">IBM Granite Status</div>', unsafe_allow_html=True)
    if st.button("🔌 Test Connection", key="btn_test_conn", use_container_width=True):
        with st.spinner("Connecting to IBM Granite…"):
            try:
                from ibm_granite import test_granite_connection
                ok, msg = test_granite_connection()
                if ok:
                    st.success(msg)
                else:
                    st.error(msg)
            except Exception as exc:
                st.error(f"Import error: {exc}")

    # ── Student info ─────────────────────────────────────────────────────────
    if st.session_state.student_name:
        st.markdown('<hr style="border-color:#E2E8F0; margin:0.8rem 0;">', unsafe_allow_html=True)
        st.markdown(f"""
<div style="background:#F5F7FB; border-radius:8px; padding:0.7rem 0.9rem;">
  <div style="font-size:0.78rem; font-weight:700; color:#526078; text-transform:uppercase; letter-spacing:0.05em;">Student</div>
  <div style="font-size:0.95rem; font-weight:700; color:#18243A; margin-top:0.2rem;">{st.session_state.student_name}</div>
  <div style="font-size:0.82rem; color:#526078;">{st.session_state.student_level} · {st.session_state.student_hours}h/week</div>
</div>
""", unsafe_allow_html=True)

PAGE = st.session_state.page


# ═══════════════════════════════════════════════════════════════════════════
# PAGE 1 — HOME DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════
if PAGE == "Home":

    name = st.session_state.student_name or "there"
    st.markdown(f'<div class="pw-page-title">Welcome back, {name}!</div>', unsafe_allow_html=True)
    st.markdown('<div class="pw-page-subtitle">Your personalized learning journey starts here.</div>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Live metrics ─────────────────────────────────────────────────────────
    total, done, pending, t_hrs, d_hrs, pct = _live_totals()
    weeks_active = len([w for w in st.session_state.weekly_plan if st.session_state.weekly_plan[w]])

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        st.metric("AI Model", "IBM Granite", "watsonx.ai")
    with c2:
        roadmap_val = "Ready ✓" if st.session_state.roadmap_generated else "Not generated"
        st.metric("Roadmap", roadmap_val)
    with c3:
        st.metric("Weeks Active", str(weeks_active), f"of 12")
    with c4:
        st.metric("Tasks Completed", str(done), f"{pending} pending")
    with c5:
        st.metric("Overall Progress", f"{pct}%")

    # ── Overall progress bar ─────────────────────────────────────────────────
    st.markdown("---")
    prog_col, info_col = st.columns([3, 1])
    with prog_col:
        st.markdown('<div class="pw-stat-label">Overall Learning Progress</div>', unsafe_allow_html=True)
        st.progress(pct / 100)
    with info_col:
        st.markdown(f"""
<div style="background:#EAF0FA; border-radius:10px; padding:0.7rem 1rem; text-align:center;">
  <div style="font-size:1.6rem; font-weight:800; color:#3978E8;">{pct}%</div>
  <div style="font-size:0.78rem; color:#526078;">{done} of {total} tasks</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("---")

    # ── Quick actions ────────────────────────────────────────────────────────
    st.markdown("#### Quick Actions")
    qa1, qa2, qa3, qa4 = st.columns(4)
    with qa1:
        if st.button("📖  Build Roadmap", use_container_width=True, key="qa_roadmap"):
            st.session_state.page = "Roadmap"
            st.rerun()
    with qa2:
        if st.button("🤖  Ask AI Assistant", use_container_width=True, key="qa_assistant"):
            st.session_state.page = "Assistant"
            st.rerun()
    with qa3:
        if st.button("📅  Weekly Planner", use_container_width=True, key="qa_planner"):
            st.session_state.page = "Planner"
            st.rerun()
    with qa4:
        if st.button("📊  View Progress", use_container_width=True, key="qa_progress"):
            st.session_state.page = "Progress"
            st.rerun()

    st.markdown("---")

    # ── How it works + Technologies ──────────────────────────────────────────
    left, right = st.columns([3, 2])
    with left:
        st.markdown("#### How PathWise AI Works")
        for num, text in [
            ("1", "**Set your profile** — enter your name, interests, skill level and available hours."),
            ("2", "**Generate your roadmap** — IBM Granite creates a 12-week personalized learning plan."),
            ("3", "**Study and track** — manage weekly tasks in the planner and mark them complete."),
            ("4", "**Get AI help** — ask the AI assistant programming questions any time."),
            ("5", "**Monitor progress** — the tracker shows your completion rate across all 12 weeks."),
        ]:
            st.markdown(f"""
<div style="display:flex; align-items:flex-start; gap:0.8rem; margin-bottom:0.6rem;">
  <div style="background:#EAF0FA; color:#3978E8; font-weight:800; font-size:0.85rem;
              border-radius:50%; width:26px; height:26px; display:flex; align-items:center;
              justify-content:center; flex-shrink:0; margin-top:2px;">{num}</div>
  <div style="font-size:0.95rem; color:#18243A;">{text}</div>
</div>
""", unsafe_allow_html=True)

    with right:
        st.markdown("#### Technologies")
        st.markdown("""
<div class="pw-card">
  <span class="pw-pill">IBM watsonx.ai</span>
  <span class="pw-pill">IBM Granite</span>
  <span class="pw-pill-teal pw-pill">Python 3</span>
  <span class="pw-pill-grey pw-pill">Streamlit</span>
  <span class="pw-pill-grey pw-pill">pandas</span>
</div>
""", unsafe_allow_html=True)
        if st.session_state.roadmap_generated:
            st.success("Your roadmap is ready. Head to the Weekly Planner to manage your tasks.")
        else:
            st.info("No roadmap yet. Fill in your profile on the Learning Roadmap page.")


# ═══════════════════════════════════════════════════════════════════════════
# PAGE 2 — LEARNING ROADMAP
# ═══════════════════════════════════════════════════════════════════════════
elif PAGE == "Roadmap":

    st.markdown('<div class="pw-page-title">Learning Roadmap</div>', unsafe_allow_html=True)
    st.markdown('<div class="pw-page-subtitle">Generate your personalized 12-week learning plan powered by IBM Granite.</div>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Profile form ──────────────────────────────────────────────────────────
    with st.form("roadmap_form", clear_on_submit=False):
        st.markdown('<div style="font-size:1.1rem; font-weight:700; color:#18243A; margin-bottom:0.8rem;">Your Profile</div>', unsafe_allow_html=True)

        col_l, col_r = st.columns(2)
        with col_l:
            name_input = st.text_input(
                "Full Name",
                value=st.session_state.student_name,
                placeholder="e.g. Kavi Sharma",
            )
            level_input = st.selectbox(
                "Current Skill Level",
                ["Beginner", "Intermediate", "Advanced"],
                index=["Beginner", "Intermediate", "Advanced"].index(st.session_state.student_level),
            )
        with col_r:
            hours_input = st.number_input(
                "Available Study Hours per Week",
                min_value=1, max_value=40,
                value=st.session_state.student_hours, step=1,
            )
            interests_input = st.multiselect(
                "Learning Interests",
                options=[
                    "Python Programming",
                    "Java Development",
                    "Web Development (HTML/CSS/JS)",
                    "Full Stack Development",
                    "Data Science & Machine Learning",
                    "Database Design (SQL)",
                    "Mobile App Development",
                    "Cloud Computing",
                    "Cybersecurity",
                    "DevOps & CI/CD",
                    "Artificial Intelligence",
                    "Game Development",
                ],
                default=st.session_state.student_interests,
            )

        skills_input = st.text_area(
            "Existing Skills",
            value=st.session_state.student_skills,
            placeholder=(
                "Describe what you already know. "
                "If starting from scratch: No prior programming experience."
            ),
            height=90,
        )
        generate_btn = st.form_submit_button("🚀  Generate My 12-Week Roadmap", use_container_width=True)

    # ── Form submission ────────────────────────────────────────────────────────
    if generate_btn:
        st.session_state.student_name      = name_input
        st.session_state.student_interests = interests_input
        st.session_state.student_skills    = skills_input
        st.session_state.student_level     = level_input
        st.session_state.student_hours     = int(hours_input)

        errors = []
        if not name_input.strip():
            errors.append("Please enter your full name.")
        if not interests_input:
            errors.append("Select at least one learning interest.")
        if not skills_input.strip():
            errors.append("Describe your existing skills (or write 'No prior experience').")

        if errors:
            for err in errors:
                st.error(err)
        else:
            with st.spinner("IBM Granite is building your personalized roadmap… (30–60 seconds)"):
                try:
                    from ibm_granite import generate_learning_pathway
                    roadmap = generate_learning_pathway(
                        name=name_input,
                        interests=interests_input,
                        skills=skills_input,
                        level=level_input,
                        weekly_hours=int(hours_input),
                    )
                    st.session_state.roadmap_text      = roadmap
                    st.session_state.roadmap_generated = True
                    st.session_state.planner_populated = False  # trigger re-import
                    st.success("Roadmap generated! Head to the Weekly Planner — tasks have been imported automatically.")
                    st.rerun()
                except Exception as exc:
                    st.error(f"Could not generate roadmap: {exc}")
                    st.info("Check that IBM_API_KEY, WATSONX_PROJECT_ID, and WATSONX_URL are set in your .env file.")

    # ── Roadmap display ────────────────────────────────────────────────────────
    if st.session_state.roadmap_generated and st.session_state.roadmap_text:
        st.markdown("---")
        st.markdown('<div style="font-size:1.1rem; font-weight:700; color:#18243A; margin-bottom:0.8rem;">Your 12-Week Learning Roadmap</div>', unsafe_allow_html=True)

        dl_col, clr_col, pln_col = st.columns([3, 1, 2])
        with dl_col:
            safe_name = re.sub(r"[^\w\-]", "_", st.session_state.student_name or "Student")
            st.download_button(
                "Download Roadmap (.md)",
                data=st.session_state.roadmap_text,
                file_name=f"PathWise_Roadmap_{safe_name}.md",
                mime="text/markdown",
            )
        with clr_col:
            if st.button("Clear", key="btn_clr_roadmap"):
                st.session_state.roadmap_text      = ""
                st.session_state.roadmap_generated = False
                st.session_state.planner_populated = False
                st.rerun()
        with pln_col:
            if st.button("📅  Go to Weekly Planner", key="btn_to_planner"):
                st.session_state.page = "Planner"
                st.rerun()

        # Parse and render week-by-week
        raw = st.session_state.roadmap_text
        week_sections = re.split(r"(?i)(###\s+Week\s+\d+[^\n]*)", raw)

        if len(week_sections) > 1:
            if week_sections[0].strip():
                with st.expander("📋 Roadmap Overview", expanded=True):
                    st.markdown(week_sections[0])

            i = 1
            while i + 1 < len(week_sections):
                header  = week_sections[i].strip()
                content = week_sections[i + 1]
                i += 2
                wm = re.search(r"(\d+)", header)
                wn = int(wm.group(1)) if wm else 0
                done_w  = sum(1 for t in st.session_state.weekly_plan.get(wn, []) if t["done"])
                total_w = len(st.session_state.weekly_plan.get(wn, []))
                badge   = f"  ·  {done_w}/{total_w} tasks done" if total_w else ""

                # Strip leading # markers so expander label shows "Week 2: …" not "### Week 2: …"
                clean_header = re.sub(r"^#+\s*", "", header)

                with st.expander(f"{clean_header}{badge}", expanded=(wn == 1)):
                    st.markdown(content)
        else:
            with st.expander("Full Roadmap", expanded=True):
                st.markdown(raw)


# ═══════════════════════════════════════════════════════════════════════════
# PAGE 3 — AI LEARNING ASSISTANT
# ═══════════════════════════════════════════════════════════════════════════
elif PAGE == "Assistant":

    st.markdown('<div class="pw-page-title">AI Learning Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="pw-page-subtitle">Ask anything about your learning journey — powered by IBM Granite.</div>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Example prompts ────────────────────────────────────────────────────────
    st.markdown('<div style="font-weight:600; color:#18243A; margin-bottom:0.5rem;">Quick questions — click to use:</div>', unsafe_allow_html=True)
    ex_cols = st.columns(3)
    examples = [
        "What is the difference between a list and a tuple in Python?",
        "How do I connect Java to a MySQL database using JDBC?",
        "Explain how REST APIs work with a simple example.",
    ]
    for i, ex_text in enumerate(examples):
        with ex_cols[i]:
            if st.button(ex_text, key=f"ex_{i}"):
                st.session_state["_prefill"] = ex_text

    st.markdown("---")

    # ── Conversation history ─────────────────────────────────────────────────
    if st.session_state.chat_history:
        st.markdown('<div style="font-weight:700; color:#18243A; margin-bottom:0.6rem;">Conversation</div>', unsafe_allow_html=True)
        for entry in st.session_state.chat_history:
            with st.chat_message("user"):
                st.markdown(entry["question"])
            with st.chat_message("assistant", avatar="🤖"):
                st.markdown(entry["answer"])
        st.markdown("---")

    # ── Input area ─────────────────────────────────────────────────────────────
    prefill_val = st.session_state.pop("_prefill", "") if "_prefill" in st.session_state else ""
    question = st.text_area(
        "Your Question",
        value=prefill_val,
        placeholder="e.g. How do I read a file in Python? / Explain OOP with a Java example.",
        height=100,
        key="assistant_question_input",
    )

    ask_col, clear_col = st.columns([3, 1])
    with ask_col:
        ask_btn = st.button("💬  Ask IBM Granite", use_container_width=True, key="btn_ask")
    with clear_col:
        if st.button("Clear History", use_container_width=True, key="btn_clear_chat"):
            st.session_state.chat_history = []
            st.rerun()

    if ask_btn:
        if not question.strip():
            st.warning("Please enter a question before clicking Ask.")
        else:
            with st.spinner("IBM Granite is thinking…"):
                try:
                    from ibm_granite import ask_learning_assistant
                    answer = ask_learning_assistant(
                        question=question,
                        student_context=_student_context(),
                    )
                    st.session_state.chat_history.append(
                        {"question": question, "answer": answer}
                    )
                    st.rerun()
                except Exception as exc:
                    st.error(f"AI Assistant error: {exc}")
                    st.info("Check that your IBM credentials in .env are correct and the IBM watsonx.ai service is reachable.")

    if not st.session_state.chat_history:
        st.info("No conversation yet. Click an example question or type your own.")


# ═══════════════════════════════════════════════════════════════════════════
# PAGE 4 — WEEKLY STUDY PLANNER
# ═══════════════════════════════════════════════════════════════════════════
elif PAGE == "Planner":

    st.markdown('<div class="pw-page-title">Weekly Study Planner</div>', unsafe_allow_html=True)
    st.markdown('<div class="pw-page-subtitle">Manage your tasks week by week. Changes are saved automatically.</div>', unsafe_allow_html=True)
    st.markdown("---")

    # ── Auto-import tasks from roadmap (once per roadmap) ─────────────────────
    if st.session_state.roadmap_generated and not st.session_state.planner_populated:
        new_tasks = _extract_weekly_tasks_from_roadmap(
            st.session_state.roadmap_text,
            st.session_state.student_hours,
        )
        if new_tasks:
            for w, tasks in new_tasks.items():
                st.session_state.weekly_plan[w] = tasks
                _sync_progress(w)
            st.session_state.planner_populated = True
            st.success(
                f"✅ Tasks automatically imported for {len(new_tasks)} weeks from your roadmap. "
                "You can add, edit or delete tasks below."
            )
        else:
            st.session_state.planner_populated = True

    # ── Week navigation — callback-based (avoids WidgetAlreadyInstantiatedError)
    #
    # Streamlit raises StreamlitWidgetAlreadyInstantiatedError when you write to
    # a widget's session-state key AFTER the widget has been rendered in the same
    # script run.  The only safe time to write to a widget key is:
    #   • BEFORE the widget is instantiated (top of the script run), OR
    #   • Inside a callback (on_click / on_change) which executes BEFORE the
    #     next render starts.
    #
    # Strategy:
    #   - st.session_state.current_week is the single authoritative value.
    #   - The number_input does NOT use a named key — it reads its value directly
    #     from st.session_state.current_week via the `value=` parameter.
    #   - The on_change callback syncs current_week from the number_input.
    #   - Prev/Next buttons use on_click callbacks to mutate current_week only;
    #     no post-render session-state writes are needed.
    # ─────────────────────────────────────────────────────────────────────────

    # Clamp to valid range on every render
    if st.session_state.current_week < 1:
        st.session_state.current_week = 1
    if st.session_state.current_week > 12:
        st.session_state.current_week = 12

    # ── Callbacks (run before the next render; safe to write state here) ──────
    def _on_week_input_change():
        """Called by number_input on_change — syncs current_week."""
        val = st.session_state.get("_week_input_widget")
        if val is not None:
            st.session_state.current_week = max(1, min(12, int(val)))

    def _on_prev_click():
        st.session_state.current_week = max(1, st.session_state.current_week - 1)

    def _on_next_click():
        st.session_state.current_week = min(12, st.session_state.current_week + 1)

    # ── Week selector row ─────────────────────────────────────────────────────
    sel_col, prev_col, next_col = st.columns([3, 1, 1])

    with sel_col:
        st.number_input(
            "Select Week",
            min_value=1, max_value=12,
            value=st.session_state.current_week,
            step=1,
            key="_week_input_widget",
            on_change=_on_week_input_change,
        )
        # Read back the authoritative value (callbacks may have updated it)
        week_num = st.session_state.current_week

    with prev_col:
        st.markdown("<br>", unsafe_allow_html=True)
        st.button(
            "← Prev",
            key="btn_nav_prev",
            use_container_width=True,
            on_click=_on_prev_click,
            disabled=(st.session_state.current_week <= 1),
        )

    with next_col:
        st.markdown("<br>", unsafe_allow_html=True)
        st.button(
            "Next →",
            key="btn_nav_next",
            use_container_width=True,
            on_click=_on_next_click,
            disabled=(st.session_state.current_week >= 12),
        )

    week_num = st.session_state.current_week

    # ── Week header + progress ──────────────────────────────────────────────
    week_tasks  = st.session_state.weekly_plan.get(week_num, [])
    done_count  = sum(1 for t in week_tasks if t["done"])
    total_count = len(week_tasks)
    week_pct    = int(done_count / total_count * 100) if total_count else 0

    st.markdown(f"""
<div class="pw-week-active">
  <div style="font-size:1.15rem; font-weight:700; color:#18243A;">Week {week_num}</div>
  <div style="font-size:0.85rem; color:#526078;">{done_count} of {total_count} tasks completed · {week_pct}%</div>
</div>
""", unsafe_allow_html=True)

    if total_count:
        st.progress(week_pct / 100)

    st.markdown("---")

    # ── Task list ───────────────────────────────────────────────────────────
    if not week_tasks:
        if st.session_state.roadmap_generated:
            st.info("No tasks were imported for this week from the roadmap. Add custom tasks below.")
        else:
            st.info("No tasks yet. Generate a roadmap first (tasks auto-import), or add tasks manually below.")
    else:
        changed = False
        for idx, task in enumerate(list(week_tasks)):
            c_check, c_text, c_hrs, c_del = st.columns([0.4, 5.5, 1.1, 0.4])

            with c_check:
                new_done = st.checkbox(
                    "",
                    value=task["done"],
                    key=f"ck_{week_num}_{idx}",
                )
            with c_text:
                if new_done:
                    st.markdown(f'<span style="text-decoration:line-through; color:#8898AA; font-size:0.92rem;">{task["task"]}</span>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<span style="font-size:0.92rem; color:#18243A;">{task["task"]}</span>', unsafe_allow_html=True)
            with c_hrs:
                st.caption(f"{task['hours']}h")
            with c_del:
                if st.button("✕", key=f"del_{week_num}_{idx}", help="Remove task"):
                    st.session_state.weekly_plan.setdefault(week_num, []).pop(idx)
                    _sync_progress(week_num)
                    st.rerun()

            if new_done != task["done"]:
                st.session_state.weekly_plan[week_num][idx]["done"] = new_done
                changed = True

        if changed:
            _sync_progress(week_num)
            st.rerun()

    st.markdown("---")

    # ── Add custom task ─────────────────────────────────────────────────────
    with st.expander("➕  Add a Custom Task", expanded=(total_count == 0)):
        with st.form(f"add_task_form_{week_num}", clear_on_submit=True):
            new_desc  = st.text_input("Task description", placeholder="e.g. Complete JDBC tutorial")
            new_hours = st.number_input("Estimated hours", min_value=0.5, max_value=40.0, value=1.0, step=0.5)
            add_btn   = st.form_submit_button("Add Task", use_container_width=True)

        if add_btn:
            if not new_desc.strip():
                st.warning("Task description cannot be empty.")
            else:
                existing_names = [t["task"].lower() for t in st.session_state.weekly_plan.get(week_num, [])]
                if new_desc.strip().lower() in existing_names:
                    st.warning("A task with that name already exists in this week.")
                else:
                    st.session_state.weekly_plan.setdefault(week_num, []).append({
                        "task":   new_desc.strip(),
                        "hours":  float(new_hours),
                        "done":   False,
                        "source": "custom",
                    })
                    _sync_progress(week_num)
                    st.success("Task added.")
                    st.rerun()

    # ── Re-import option ────────────────────────────────────────────────────
    if st.session_state.roadmap_generated:
        st.markdown("---")
        reimport_col, _ = st.columns([2, 3])
        with reimport_col:
            if st.button("🔄  Re-import All Tasks from Roadmap", key="btn_reimport"):
                st.session_state.planner_populated = False
                st.session_state.weekly_plan       = {}
                st.session_state.progress_data     = {}
                st.rerun()


# ═══════════════════════════════════════════════════════════════════════════
# PAGE 5 — PROGRESS TRACKER
# ═══════════════════════════════════════════════════════════════════════════
elif PAGE == "Progress":

    st.markdown('<div class="pw-page-title">Progress Tracker</div>', unsafe_allow_html=True)
    st.markdown('<div class="pw-page-subtitle">Your learning progress across all 12 weeks.</div>', unsafe_allow_html=True)
    st.markdown("---")

    weekly_plan = st.session_state.weekly_plan

    if not weekly_plan:
        st.info("No tasks have been added yet. Go to the Weekly Planner to add tasks, then return here.")
    else:
        total, done, pending, t_hrs, d_hrs, pct = _live_totals()

        # ── Summary metrics ───────────────────────────────────────────────────
        m1, m2, m3, m4, m5 = st.columns(5)
        with m1: st.metric("Total Tasks",   str(total))
        with m2: st.metric("Completed",     str(done))
        with m3: st.metric("Pending",       str(pending))
        with m4: st.metric("Hours Done",    f"{d_hrs:.1f}h")
        with m5: st.metric("Progress",      f"{pct}%")

        st.markdown("---")
        st.markdown('<div class="pw-stat-label" style="margin-bottom:0.4rem;">Overall Progress</div>', unsafe_allow_html=True)
        st.progress(pct / 100)
        st.caption(f"{done} of {total} tasks completed · {d_hrs:.1f}h of {t_hrs:.1f}h")

        st.markdown("---")

        # ── Bar chart ─────────────────────────────────────────────────────────
        chart_rows = []
        for w in range(1, 13):
            tasks = weekly_plan.get(w, [])
            if not tasks:
                continue
            done_w = sum(1 for t in tasks if t["done"])
            chart_rows.append({
                "Week":      f"Wk {w}",
                "Completed": done_w,
                "Remaining": len(tasks) - done_w,
            })

        if chart_rows:
            st.markdown("#### Weekly Task Completion")
            chart_df = pd.DataFrame(chart_rows).set_index("Week")
            st.bar_chart(chart_df, color=["#3978E8", "#E2E8F0"])

        st.markdown("---")
        st.markdown("#### Week-by-Week Details")

        # ── Per-week rows ─────────────────────────────────────────────────────
        for w in range(1, 13):
            tasks = weekly_plan.get(w, [])
            if not tasks:
                continue
            done_w    = sum(1 for t in tasks if t["done"])
            total_w   = len(tasks)
            pct_w     = int(done_w / total_w * 100) if total_w else 0
            hrs_done  = sum(t["hours"] for t in tasks if t["done"])
            hrs_total = sum(t["hours"] for t in tasks)
            is_cur    = (w == st.session_state.current_week)

            with st.expander(
                f"Week {w}  —  {done_w}/{total_w} tasks  ({pct_w}%)",
                expanded=is_cur,
            ):
                st.progress(pct_w / 100)
                st.caption(f"{hrs_done:.1f}h done of {hrs_total:.1f}h planned")
                for task in tasks:
                    icon = "✅" if task["done"] else "⬜"
                    source_tag = ""
                    if task.get("source") == "custom":
                        source_tag = ' <span style="font-size:0.72rem; color:#3978E8; background:#EAF0FA; border-radius:4px; padding:1px 6px; font-weight:600;">custom</span>'
                    st.markdown(
                        f'{icon} {task["task"]} <span style="color:#8898AA; font-size:0.82rem;">· {task["hours"]}h</span>{source_tag}',
                        unsafe_allow_html=True,
                    )

        st.markdown("---")

        # ── Motivational banner ────────────────────────────────────────────────
        if pct == 100:
            st.balloons()
            st.success("🎉 Congratulations! You've completed your entire 12-week roadmap!")
        elif pct >= 75:
            st.success("🔥 Excellent progress! You're in the final stretch — keep going.")
        elif pct >= 50:
            st.info("📈 Halfway there! Consistency is what separates learners who finish.")
        elif pct >= 25:
            st.info("💪 Good start! Show up every week and you'll get there.")
        else:
            st.info("🚀 Your journey is just beginning. Complete your first task to get started.")

        # ── Reset ──────────────────────────────────────────────────────────────
        with st.expander("Reset All Progress"):
            st.warning("This clears all tasks from the planner. Your roadmap text is preserved.")
            if st.button("Confirm Reset", type="primary", key="btn_reset_all"):
                st.session_state.weekly_plan       = {}
                st.session_state.progress_data     = {}
                st.session_state.planner_populated = False
                st.session_state.current_week      = 1
                st.success("All task data cleared.")
                st.rerun()
