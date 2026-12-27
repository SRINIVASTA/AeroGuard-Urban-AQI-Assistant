import streamlit as st
import extra_streamlit_components as stx
from github import Github
from datetime import datetime, timedelta
import uuid
import pytz

def _push_log_to_github(visitor_id: str, ref_source: str, city_queried: str = "", visitor_note: str = ""):
    try:
        token = st.secrets.get("github", {}).get("token")
        repo_name = st.secrets.get("github", {}).get("log_repo")
        if not token or not repo_name:
            return

        g = Github(token)
        repo = g.get_repo(repo_name)
        file_path = "aeroguard_visits.csv"
        contents = repo.get_contents(file_path)

        ist_now = datetime.now(pytz.timezone("Asia/Kolkata")).strftime("%Y-%m-%d %H:%M:%S")
        clean_note = visitor_note.replace(",", ";").strip()
        clean_city = city_queried.replace(",", ";").strip()
        new_row = f"{ist_now},AeroGuard-AQI,{visitor_id},{ref_source},{clean_city},{clean_note}\n"

        repo.update_file(
            path=file_path,
            message=f"Visit log [{ref_source}]",
            content=contents.decoded_content.decode("utf-8") + new_row,
            sha=contents.sha
        )
    except Exception:
        pass  # Fails silently so live user sessions are never disrupted

def init_cookie_manager():
    cookie_manager = stx.CookieManager(key="aeroguard_cookies")
    consent = cookie_manager.get("cookie_consent")
    visitor_id = cookie_manager.get("visitor_id")

    @st.dialog("Privacy & Cookie Settings")
    def show_consent_dialog():
        st.write(
            "AeroGuard uses essential cookies to remember your last monitored city, "
            "persona preference, and session continuity."
        )
        c1, c2 = st.columns(2)
        if c1.button("Accept All", type="primary", use_container_width=True):
            uid = visitor_id or str(uuid.uuid4())[:8]
            exp = datetime.now() + timedelta(days=30)
            cookie_manager.set("cookie_consent", "accepted", expires_at=exp, key="c_acc")
            cookie_manager.set("visitor_id", uid, expires_at=exp, key="id_acc")
            st.rerun()
        if c2.button("Essential Only", use_container_width=True):
            exp = datetime.now() + timedelta(days=30)
            cookie_manager.set("cookie_consent", "essential", expires_at=exp, key="c_ess")
            st.rerun()

    if consent is None:
        show_consent_dialog()
        return cookie_manager, None

    # Log initial visit once per browser session if accepted
    ref_source = st.query_params.get("ref", "direct")
    if consent == "accepted" and visitor_id and "visit_logged" not in st.session_state:
        st.session_state["visit_logged"] = True
        _push_log_to_github(visitor_id=visitor_id, ref_source=ref_source)

    return cookie_manager, visitor_id

def render_recruiter_checkin(visitor_id: str | None):
    with st.sidebar.expander("🤝 Hiring / Client Check-In", expanded=False):
        st.caption("Reviewing AeroGuard for a role or project? Leave a quick note.")
        name_org = st.text_input("Name & Organization", placeholder="e.g., Priya - LPL Financial")
        if st.button("Send Note", use_container_width=True) and name_org:
            ref_source = st.query_params.get("ref", "direct")
            uid = visitor_id or "anonymous"
            _push_log_to_github(visitor_id=uid, ref_source=ref_source, visitor_note=name_org)
            st.success("Thank you! Logged for @SRINIVASTA.")
