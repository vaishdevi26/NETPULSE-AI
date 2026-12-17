
import streamlit as st
import hmac

# ============================================================
# NETPULSE AI - ENTERPRISE SIGN IN
# ============================================================

st.set_page_config(
    page_title="NETPULSE AI | Sign In",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# SESSION STATE
# ============================================================

defaults = {
    "authenticated": False,
    "user_email": "",
    "user_role": "",
    "theme": "Dark",
    "show_password": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ============================================================
# THEME
# ============================================================

theme = st.session_state.theme

if theme == "Dark":
    BG = "#0B0D25"
    CARD = "#292941"
    TEXT = "#FFFFFF"
    MUTED = "#B9B9CC"
    INPUT = "#34344D"
    BORDER = "#484862"
    ACCENT = "#7138F5"
else:
    BG = "#F2F3FA"
    CARD = "#FFFFFF"
    TEXT = "#19213A"
    MUTED = "#64748B"
    INPUT = "#F4F5FA"
    BORDER = "#D9DDEA"
    ACCENT = "#6941C6"

# ============================================================
# CSS - CYBERSECURITY DESIGN
# ============================================================

st.markdown(f"""
<style>

#MainMenu, footer, header {{
    visibility: hidden;
}}

.stApp {{
    background:
        radial-gradient(
            ellipse at 20% 90%,
            rgba(104, 64, 230, 0.20),
            transparent 45%
        ),
        radial-gradient(
            ellipse at 85% 100%,
            rgba(30, 125, 220, 0.17),
            transparent 42%
        ),
        {BG};
    color: {TEXT};
}}

.stApp::before {{
    content: "";
    position: fixed;
    inset: 45% 0 0 0;
    pointer-events: none;
    z-index: 0;
    background-image: radial-gradient(
        circle,
        rgba(155, 145, 240, 0.55) 1.5px,
        transparent 2px
    );
    background-size: 19px 19px;
    mask-image: linear-gradient(
        to top,
        black,
        transparent 95%
    );
    opacity: 0.30;
}}

.block-container {{
    max-width: 1500px;
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    position: relative;
    z-index: 1;
}}

h1, h2, h3, h4, p, label {{
    color: {TEXT} !important;
}}

.brand-title {{
    font-size: 43px;
    font-weight: 800;
    letter-spacing: 2px;
    color: {TEXT};
}}

.brand-subtitle {{
    color: {MUTED};
    font-size: 12px;
    letter-spacing: 5px;
    margin-top: 12px;
}}

.brand-shield {{
    font-size: 65px;
    color: {ACCENT};
}}

.hero-heading {{
    font-size: 38px;
    font-weight: 800;
    line-height: 1.4;
    color: {TEXT};
    margin-top: 85px;
}}

.hero-description {{
    font-size: 16px;
    line-height: 1.9;
    color: {MUTED};
    max-width: 590px;
    margin-top: 22px;
}}

.feature-list {{
    color: {TEXT};
    font-size: 14px;
    line-height: 2.5;
    margin-top: 28px;
}}

.login-card {{
    background: {CARD};
    border: 1px solid {BORDER};
    border-radius: 24px;
    padding: 35px;
    min-height: 650px;
    box-shadow: 0 20px 65px rgba(0,0,0,0.16);
}}

.login-title {{
    color: {TEXT};
    font-size: 35px;
    font-weight: 750;
}}

.login-subtitle {{
    color: {MUTED};
    font-size: 14px;
}}

.stTextInput input {{
    background: {INPUT} !important;
    color: {TEXT} !important;
    border: 1px solid {BORDER} !important;
    border-radius: 25px !important;
    min-height: 49px;
    padding-left: 18px;
}}

.stTextInput label {{
    color: {TEXT} !important;
    font-weight: 600;
}}

.stButton button,
.stFormSubmitButton button {{
    background: {ACCENT} !important;
    color: white !important;
    border: none !important;
    border-radius: 30px !important;
    min-height: 49px;
    font-weight: 700;
    width: 100%;
}}

.stButton button:hover,
.stFormSubmitButton button:hover {{
    filter: brightness(1.15);
}}

.stCheckbox label {{
    color: {MUTED} !important;
}}

a {{
    color: #A78BFA !important;
}}

.footer {{
    color: {MUTED};
    font-size: 12px;
    text-align: center;
    padding: 25px 0;
}}

[data-testid="stVerticalBlockBorderWrapper"] {{
    border-color: {BORDER} !important;
    border-radius: 18px;
    background: {CARD};
}}

@media(max-width: 800px) {{
    .brand-title {{
        font-size: 30px;
    }}
    .hero-heading {{
        font-size: 28px;
        margin-top: 35px;
    }}
}}

</style>
""", unsafe_allow_html=True)

# ============================================================
# TOP BAR - THEME SELECTION
# ============================================================

top1, top2 = st.columns([7, 2])

with top2:
    selected_theme = st.radio(
        "Theme",
        ["Dark", "Light"],
        horizontal=True,
        label_visibility="collapsed",
        index=0 if theme == "Dark" else 1
    )

    if selected_theme != theme:
        st.session_state.theme = selected_theme
        st.rerun()

# ============================================================
# AUTHENTICATION
# ============================================================

def authenticate(email, password):

    users = st.secrets.get("users", {})
    account = users.get(email.strip().lower())

    if not account:
        return False, None

    stored_password = str(account.get("password", ""))

    if hmac.compare_digest(password, stored_password):
        return True, account.get("role", "User")

    return False, None


def logout():
    st.session_state.authenticated = False
    st.session_state.user_email = ""
    st.session_state.user_role = ""
    st.rerun()


# ============================================================
# AUTHENTICATED VIEW
# ============================================================

if st.session_state.authenticated:

    st.markdown(
        f"""
        <div class="login-card">
            <div class="brand-title">🛡️ NETPULSE AI</div>
            <br>
            <div class="login-title">Welcome to your Network Operations Center</div>
            <p class="login-subtitle">
                Your account has been authenticated.
            </p>
            <br>
            <b>Signed in:</b> {st.session_state.user_email}
            <br><br>
            <b>Role:</b> {st.session_state.user_role}
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("SIGN OUT", use_container_width=True):
        logout()

    st.info(
        "Connect the existing NETPULSE AI dashboard modules "
        "to this authenticated application view."
    )

    st.stop()

# ============================================================
# MAIN LOGIN LAYOUT
# ============================================================

left, right = st.columns(
    [1.12, 0.88],
    gap="large"
)

# ============================================================
# LEFT SIDE - PROJECT EXPLANATION
# ============================================================

with left:

    st.markdown(
        f"""
        <div style="padding:45px 20px 20px 15px;">

            <div>
                <span class="brand-shield">◈</span>
                <span class="brand-title"> NETPULSE AI</span>
            </div>

            <div class="brand-subtitle">
                NETWORK INTELLIGENCE PLATFORM
            </div>

            <div class="hero-heading">
                Intelligent Networks.<br>
                Smarter Security.<br>
                Complete Control.
            </div>

            <div class="hero-description">
                NETPULSE AI is an integrated network intelligence
                and IT operations platform designed to monitor
                network infrastructure, identify security threats,
                predict bandwidth requirements and simplify
                enterprise IT administration.
            </div>

            <div class="feature-list">

                ◈ &nbsp; Real-Time Network Monitoring<br>

                ◈ &nbsp; AI-Based Bandwidth Forecasting<br>

                ◈ &nbsp; Firewall & Website Access Monitoring<br>

                ◈ &nbsp; Network Anomaly Detection<br>

                ◈ &nbsp; ILL Billing & Invoice Management<br>

                ◈ &nbsp; Microsoft 365 & IT Administration<br>

                ◈ &nbsp; Intelligent Log Analysis

            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

# ============================================================
# RIGHT SIDE - SIGN IN
# ============================================================

with right:

    st.markdown(
        '<div style="padding:25px 10px 10px 10px;"></div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.markdown(
            """
            <div class="login-title">Sign in</div>
            <br>
            <div class="login-subtitle">
                Sign in to access your Network Operations Center.
            </div>
            <br><br>
            """,
            unsafe_allow_html=True
        )

        with st.form("netpulse_login", clear_on_submit=False):

            email = st.text_input(
                "E-mail Address",
                placeholder="name@company.com"
            )

            password = st.text_input(
                "Password",
                placeholder="Enter your password",
                type=(
                    "default"
                    if st.session_state.show_password
                    else "password"
                )
            )

            show = st.checkbox(
                "Show password",
                value=st.session_state.show_password
            )

            st.markdown(" ")

            submitted = st.form_submit_button(
                "SIGN IN  →",
                use_container_width=True
            )

            if show != st.session_state.show_password:
                st.session_state.show_password = show
                st.rerun()

            if submitted:

                if not email.strip() or not password:
                    st.error(
                        "Please enter your email address and password."
                    )

                elif "@" not in email:
                    st.error("Please enter a valid email address.")

                else:

                    success, role = authenticate(email, password)

                    if success:

                        st.session_state.authenticated = True
                        st.session_state.user_email = (
                            email.strip().lower()
                        )
                        st.session_state.user_role = role

                        st.rerun()

                    else:
                        st.error(
                            "Invalid email or password. "
                            "Please try again."
                        )

        st.markdown(
            """
            <div style="text-align:right; padding:5px 0 15px 0;">
                <a href="https://passwordreset.microsoftonline.com/">
                    Forgot Password?
                </a>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.divider()

        st.markdown(
            f"""
            <div style="text-align:center;color:{MUTED};font-size:12px;">
                🔒 Secure Enterprise Access
                <br><br>
                Authorized personnel only.
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        """
        <div class="footer">
            NETPULSE AI | Network Intelligence Platform
            <br>
            © 2026 NETPULSE AI. All rights reserved.
        </div>
        """,
        unsafe_allow_html=True
    )

