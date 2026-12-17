"""
JobGuard AI — Main Streamlit Application Entry Point
Run: streamlit run app.py
"""
import streamlit as st
import sys
import os

# ── Path Setup ────────────────────────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import APP_TITLE, APP_SUBTITLE
from database.db_manager import init_database
from utils.css_loader import load_css
from auth.auth_manager import is_logged_in, is_admin, logout

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="JobGuard AI — Fake Job Detection Platform",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": None,
        "Report a bug": None,
        "About": "JobGuard AI v1.0 — AI-Powered Career Safety Platform",
    },
)

# ── Initialize Database (once) ─────────────────────────────────────────────────
@st.cache_resource
def startup():
    init_database()

startup()

# ── Load Global CSS ────────────────────────────────────────────────────────────
load_css()

# ── Session Defaults ───────────────────────────────────────────────────────────
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "nav_page" not in st.session_state:
    st.session_state["nav_page"] = "🏠 Home"

# ── Navigation Config ──────────────────────────────────────────────────────────
PAGES_PUBLIC = [
    "🏠 Home",
    "🔑 Login / Register",
]

PAGES_USER = [
    "📊 Dashboard",
    "💼 Job Portal",
    "🔬 Job Analyzer",
    "📄 Resume Analyzer",
    "👤 Profile",
]

PAGES_ADMIN = [
    "🛡️ Admin Panel",
]

# ── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    # Logo
    st.markdown("""
    <div class="sidebar-logo">
        <div style="font-size:2.5rem;margin-bottom:0.3rem">🛡️</div>
        <div class="sidebar-logo-text">JobGuard AI</div>
        <div style="color:#64748b;font-size:0.75rem;margin-top:0.2rem">Career Safety Platform</div>
    </div>""", unsafe_allow_html=True)

    # User info pill
    if is_logged_in():
        name = st.session_state.get("user_name", "User")
        role_badge = "🔴 Admin" if is_admin() else "🟢 User"
        st.markdown(f"""
        <div style="background:rgba(108,99,255,0.1);border:1px solid rgba(108,99,255,0.3);
                    border-radius:12px;padding:0.7rem 1rem;margin-bottom:1rem;
                    display:flex;align-items:center;gap:0.7rem">
            <div style="width:36px;height:36px;border-radius:50%;
                        background:linear-gradient(135deg,#6C63FF,#06b6d4);
                        display:flex;align-items:center;justify-content:center;
                        font-weight:700;font-size:0.9rem;flex-shrink:0">
                {name[0].upper()}
            </div>
            <div>
                <div style="color:#e2e8f0;font-weight:600;font-size:0.9rem">{name}</div>
                <div style="color:#64748b;font-size:0.75rem">{role_badge}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    # ── Build navigation list ────────────────────────────────────────────
    all_nav_pages = PAGES_PUBLIC.copy()
    if is_logged_in() and not is_admin():
        all_nav_pages += PAGES_USER
    all_nav_pages += PAGES_ADMIN

    # Resolve nav_page to display label
    nav_page_mapping = {
        "Home":              "🏠 Home",
        "Login / Register":  "🔑 Login / Register",
        "Dashboard":         "📊 Dashboard",
        "Job Portal":        "💼 Job Portal",
        "Job Analyzer":      "🔬 Job Analyzer",
        "Resume Analyzer":   "📄 Resume Analyzer",
        "Profile":           "👤 Profile",
        "Admin Panel":       "🛡️ Admin Panel",
    }

    # Apply any programmatic navigation
    pending = st.session_state.get("nav_page", "🏠 Home")
    resolved = nav_page_mapping.get(pending, pending)
    if resolved in all_nav_pages:
        default_idx = all_nav_pages.index(resolved)
    else:
        default_idx = 0

    # Section labels
    st.markdown('<div style="color:#64748b;font-size:0.72rem;font-weight:600;letter-spacing:0.08em;padding:0.3rem 0.2rem">NAVIGATION</div>', unsafe_allow_html=True)

    selected = st.radio(
        "Navigation",
        all_nav_pages,
        index=default_idx,
        key="main_nav_radio",
        label_visibility="collapsed",
    )
    st.session_state["nav_page"] = selected

    st.markdown("<br>", unsafe_allow_html=True)

    # Quick Actions
    if is_logged_in() and not is_admin():
        st.markdown('<div style="color:#64748b;font-size:0.72rem;font-weight:600;letter-spacing:0.08em;padding:0.3rem 0.2rem">QUICK ACTIONS</div>', unsafe_allow_html=True)
        col_q1, col_q2 = st.columns(2)
        with col_q1:
            if st.button("🔬 Analyze", key="quick_analyze", use_container_width=True):
                st.session_state["nav_page"] = "🔬 Job Analyzer"
                st.rerun()
        with col_q2:
            if st.button("💼 Jobs", key="quick_jobs", use_container_width=True):
                st.session_state["nav_page"] = "💼 Job Portal"
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Logout
    if is_logged_in():
        if st.button("🚪 Logout", key="sidebar_logout", use_container_width=True):
            logout()
            st.session_state["nav_page"] = "🏠 Home"
            st.rerun()

    # Footer
    st.markdown("""
    <div style="position:fixed;bottom:1rem;left:0;width:100%;padding:0 1rem;box-sizing:border-box">
        <div style="background:rgba(15,14,23,0.9);border-top:1px solid rgba(108,99,255,0.2);
                    padding:0.7rem;text-align:center;border-radius:8px">
            <div style="color:#64748b;font-size:0.72rem">🛡️ JobGuard AI v1.0</div>
            <div style="color:#475569;font-size:0.68rem;margin-top:0.2rem">
                Protecting careers with AI
            </div>
        </div>
    </div>""", unsafe_allow_html=True)

# ── Page Router ────────────────────────────────────────────────────────────────
page = st.session_state.get("nav_page", "🏠 Home")

if page == "🏠 Home":
    from pages.home import render
    render()

elif page == "🔑 Login / Register":
    from pages.login import render
    render()

elif page == "📊 Dashboard":
    from pages.dashboard import render
    render()

elif page == "💼 Job Portal":
    from pages.job_portal import render
    render()

elif page == "🔬 Job Analyzer":
    from pages.job_analyzer import render
    render()

elif page == "📄 Resume Analyzer":
    from pages.resume_analyzer import render
    render()

elif page == "👤 Profile":
    from pages.profile import render
    render()

elif page == "🛡️ Admin Panel":
    from pages.admin_panel import render
    render()

else:
    from pages.home import render
    render()
