
import streamlit as st
import pandas as pd
from datetime import date, timedelta

st.set_page_config(
    page_title="NETPULSE AI | Network Operations Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================
# SESSION DATA
# =========================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "email" not in st.session_state:
    st.session_state.email = ""

if "role" not in st.session_state:
    st.session_state.role = "Admin"

if "tickets" not in st.session_state:
    st.session_state.tickets = [
        {"Ticket": "NET-1001", "Issue": "ILL bandwidth high",
         "Priority": "High", "Status": "Open"},
        {"Ticket": "NET-1002", "Issue": "Firewall capacity",
         "Priority": "Critical", "Status": "Open"},
        {"Ticket": "NET-1003", "Issue": "Network latency",
         "Priority": "Medium", "Status": "Investigating"}
    ]

if "invoices" not in st.session_state:
    st.session_state.invoices = [
        {"Vendor": "Tata ILL", "Cycle": "Monthly",
         "Amount": 25000, "Due Date": date.today()+timedelta(days=15)},
        {"Vendor": "ACT", "Cycle": "Quarterly",
         "Amount": 45000, "Due Date": date.today()+timedelta(days=25)},
        {"Vendor": "Airtel ILL", "Cycle": "Yearly",
         "Amount": 120000, "Due Date": date.today()+timedelta(days=40)}
    ]

# =========================================
# PROFESSIONAL THEME
# =========================================

st.markdown("""
<style>
.stApp {
    background: #0B1220;
    color: #E5E7EB;
}

[data-testid="stAppViewContainer"] {
    background: #0B1220;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4, p, label {
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background: #111C32;
    border-right: 1px solid #283650;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

[data-testid="stMetric"] {
    background: #17243B;
    border: 1px solid #2C3B57;
    border-radius: 13px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #A5B4CF !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

[data-testid="stMetricDelta"] {
    color: #86EFAC !important;
}

input, textarea {
    background: #17243B !important;
    color: #FFFFFF !important;
    border: 1px solid #354765 !important;
}

div[data-baseweb="select"] > div {
    background: #17243B !important;
    color: white !important;
    border-color: #354765 !important;
}

div[data-testid="stForm"] {
    background: #17243B;
    padding: 24px;
    border: 1px solid #354765;
    border-radius: 16px;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] button {
    background: #7655D9;
    color: white;
    border: 1px solid #7655D9;
    border-radius: 9px;
    font-weight: 600;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background: #9275EB;
    color: white;
    border-color: #9275EB;
}

[data-testid="stDataFrame"] {
    border: 1px solid #354765;
    border-radius: 10px;
}

hr {
    border-color: #354765;
}

.login-background {
    background: linear-gradient(140deg, #111C32, #25204C);
    border: 1px solid #354765;
    border-radius: 20px;
    padding: 38px 30px;
    min-height: 470px;
}

.brand-title {
    color: #FFFFFF;
    font-size: 36px;
    font-weight: 800;
    letter-spacing: 1px;
}

.brand-subtitle {
    color: #A5B4CF;
    font-size: 11px;
    letter-spacing: 3px;
}

.login-title {
    color: #FFFFFF;
    font-size: 32px;
    font-weight: 750;
}

.login-description {
    color: #CBD5E1;
    font-size: 15px;
    line-height: 1.8;
}

.login-card {
    background: #17243B;
    border: 1px solid #354765;
    border-radius: 20px;
    padding: 30px;
    min-height: 470px;
}

.small-muted {
    color: #94A3B8;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# LOGIN PAGE
# =========================================

if not st.session_state.logged_in:

    st.markdown("<br>", unsafe_allow_html=True)

    left, right = st.columns([1.05, 1], gap="large")

    with left:

        st.markdown("""
        <div class="login-background">

            <div class="brand-title">🛡️ NETPULSE AI</div>

            <div class="brand-subtitle">
                NETWORK INTELLIGENCE PLATFORM
            </div>

            <br><br><br>

            <div class="login-title">
                Intelligent Networks.<br>
                Smarter Security.<br>
                Complete Control.
            </div>

            <br>

            <div class="login-description">
                Your centralized platform for network monitoring,
                firewall security, bandwidth intelligence and
                IT infrastructure management.
            </div>

            <br>

            <p>◈ Real-time Network Monitoring</p>
            <p>◈ AI Bandwidth Forecasting</p>
            <p>◈ Intelligent Firewall Monitoring</p>
            <p>◈ Network Anomaly Detection</p>
            <p>◈ ILL Billing & Invoice Management</p>

            <br>

            <div class="small-muted">
                NETWORK OPERATIONS CENTER | VERSION 2.0
            </div>

        </div>
        """, unsafe_allow_html=True)

    with right:

        st.markdown("""
        <div class="login-card">

            <div class="login-title">Welcome Back</div>

            <div class="login-description">
                Sign in to access your Network Operations Center.
            </div>

            <br>

        </div>
        """, unsafe_allow_html=True)

        with st.form("netpulse_login"):

            email = st.text_input(
                "Work Email",
                placeholder="name@company.com"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            role = st.selectbox(
                "Access Role",
                ["Admin", "IT Support", "User"]
            )

            login = st.form_submit_button(
                "SIGN IN  →",
                use_container_width=True
            )

            if login:

                if email.strip() and password:

                    st.session_state.logged_in = True
                    st.session_state.email = email.strip()
                    st.session_state.role = role

                    st.rerun()

                else:
                    st.error("Please enter your email and password.")

        st.markdown("""
        <div style="text-align:right; padding-top:8px;">
        <a href="https://passwordreset.microsoftonline.com/"
           target="_blank"
           style="color:#A78BFA;font-weight:600;
           text-decoration:none;">
           Forgot Password?
        </a>
        </div>

        <br>

        <div style="text-align:center;color:#94A3B8;font-size:13px;">
        🔒 Authorized Personnel Only
        <br><br>
        NETPULSE AI | Network Security Center
        </div>
        """, unsafe_allow_html=True)

    st.stop()


# =========================================
# SIDEBAR
# =========================================

st.sidebar.markdown("""
<div style="padding:12px 0;">
<div style="font-size:25px;font-weight:800;color:white;">
🛡️ NETPULSE AI
</div>
<div style="font-size:10px;letter-spacing:2px;color:#A5B4CF;">
NETWORK OPERATIONS CENTER
</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

pages = [
    "Overview",
    "Network Monitoring",
    "Bandwidth Forecast",
    "Firewall Monitoring",
    "Blocked Websites",
    "Anomaly Detection",
    "AI Log Analyst",
    "Ticket Management",
    "ILL Billing & Invoices",
    "Reports",
    "User Management",
    "Security & Settings"
]

page = st.sidebar.radio("NAVIGATION", pages)

st.sidebar.divider()

st.sidebar.markdown("### Account")
st.sidebar.write(st.session_state.email)
st.sidebar.caption("Role: " + st.session_state.role)

if st.sidebar.button("Sign Out", use_container_width=True):
    st.session_state.logged_in = False
    st.rerun()

st.sidebar.divider()
st.sidebar.caption("NETPULSE AI v2.0")
st.sidebar.caption("Demonstration Environment")


# =========================================
# COMMON HEADER
# =========================================

st.markdown("""
<div style="display:flex;align-items:center;gap:10px;">
<div style="font-size:26px;font-weight:800;color:#FFFFFF;">
NETWORK INTELLIGENCE CENTER
</div>
</div>
<div style="color:#94A3B8;font-size:13px;">
Centralized Network Monitoring & Security Management
</div>
""", unsafe_allow_html=True)

st.divider()


# =========================================
# 1. OVERVIEW
# =========================================

if page == "Overview":

    st.subheader("Executive Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Bandwidth Usage", "68.4%", "+4.2%")
    c2.metric("Network Uptime", "99.92%")
    c3.metric("Active Anomalies", "04")
    c4.metric("Open Tickets", len(st.session_state.tickets))

    st.markdown("### Network Bandwidth Utilization")

    chart = pd.DataFrame({
        "Time": [
            "08:00", "09:00", "10:00", "11:00",
            "12:00", "13:00", "14:00", "15:00",
            "16:00", "17:00"
        ],
        "Bandwidth": [42, 48, 53, 49, 65, 61, 72, 68, 74, 68]
    })

    st.line_chart(chart.set_index("Time"))

    left, right = st.columns(2)

    with left:

        st.markdown("### Infrastructure Status")
        st.success("Primary ILL - Operational")
        st.success("Firewall - Operational")
        st.success("Network connectivity - Operational")

    with right:

        st.markdown("### Intelligent Alerts")
        st.warning("Bandwidth forecast approaching 80%")
        st.error("Firewall capacity: 49 / 50")
        st.info("Blocked website events detected")


# =========================================
# 2. NETWORK MONITORING
# =========================================

elif page == "Network Monitoring":

    st.subheader("Network Infrastructure Monitoring")

    a, b, c = st.columns(3)

    a.metric("Primary ILL", "Online")
    b.metric("Latency", "24 ms")
    c.metric("Packet Loss", "0.2%")

    network = pd.DataFrame([
        ["Chennai", "Tata ILL", "100 Mbps", "Online"],
        ["Bangalore", "ACT", "200 Mbps", "Online"],
        ["Coimbatore", "Airtel", "100 Mbps", "Online"],
        ["Kauvery", "Tata ILL", "100 Mbps", "Online"]
    ], columns=["Location", "ISP", "Bandwidth", "Status"])

    st.dataframe(network, use_container_width=True)


# =========================================
# 3. BANDWIDTH FORECAST
# =========================================

elif page == "Bandwidth Forecast":

    st.subheader("AI Bandwidth Forecasting")

    a, b, c = st.columns(3)

    a.metric("Current Usage", "68.4%")
    b.metric("Forecast Usage", "86%")
    c.metric("Alert Threshold", "80%")

    st.progress(0.684)

    st.warning("Demo prediction: Link may exceed 80% utilization next month.")

    st.markdown("### Forecasting Workflow")

    st.write("1. Daily SNMP / ILL data collection")
    st.write("2. Historical bandwidth analysis")
    st.write("3. Prophet / LSTM forecasting")
    st.write("4. 80% threshold monitoring")
    st.write("5. Outlook / Teams alert notification")

    st.caption("Forecast figures are demonstration data, not model predictions.")


# =========================================
# 4. FIREWALL MONITORING
# =========================================

elif page == "Firewall Monitoring":

    st.subheader("Firewall Capacity & Security Monitoring")

    firewall = st.selectbox(
        "Select Firewall Vendor",
        [
            "Fortinet FortiGate",
            "Sophos",
            "Cisco",
            "TP-Link Omada",
            "Palo Alto",
            "MikroTik",
            "Other"
        ]
    )

    st.write("Selected firewall:", firewall)

    st.markdown("### Client Capacity")

    maximum = st.number_input(
        "Maximum Configured Clients",
        min_value=1,
        max_value=10000,
        value=50
    )

    connected = st.number_input(
        "Currently Connected Clients",
        min_value=0,
        max_value=10000,
        value=49
    )

    remaining = maximum - connected

    a, b, c = st.columns(3)

    a.metric("Connected", connected)
    b.metric("Maximum", maximum)
    c.metric("Available", remaining)

    st.progress(min(connected / maximum, 1.0))

    if remaining <= 1:
        st.error("CRITICAL: Firewall client capacity nearly full.")

    elif remaining <= 5:
        st.warning("WARNING: Firewall capacity approaching limit.")

    else:
        st.success("Firewall capacity normal.")

    st.info("Real-time firewall monitoring requires vendor API integration.")


# =========================================
# 5. BLOCKED WEBSITES
# =========================================

elif page == "Blocked Websites":

    st.subheader("Firewall Website Access Monitoring")

    websites = pd.DataFrame([
        ["09:14", "192.168.1.105", "example-site.com", "Blocked"],
        ["09:22", "192.168.1.110", "social-site.com", "Blocked"],
        ["10:05", "192.168.1.115", "unknown-site.com", "Blocked"],
        ["10:41", "192.168.1.105", "example-site.com", "Blocked"]
    ], columns=["Time", "Source IP", "Website", "Action"])

    st.dataframe(websites, use_container_width=True)

    st.info("Sample firewall logs. Actual user and website identification requires firewall log integration.")


# =========================================
# 6. ANOMALY DETECTION
# =========================================

elif page == "Anomaly Detection":

    st.subheader("Network Anomaly Detection")

    anomalies = pd.DataFrame([
        ["192.168.1.105", "Latency Spike", "High", "Open"],
        ["192.168.1.110", "Traffic Spike", "Medium", "Review"],
        ["ILL-WAN-01", "Packet Loss", "High", "Open"],
        ["192.168.1.115", "DNS Request Burst", "Low", "Review"]
    ], columns=["Source", "Anomaly", "Severity", "Status"])

    st.dataframe(anomalies, use_container_width=True)

    st.write("Planned detection engine: Isolation Forest / Autoencoder.")


# =========================================
# 7. AI LOG ANALYST
# =========================================

elif page == "AI Log Analyst":

    st.subheader("AI Router & Firewall Log Analyst")

    log = st.text_area(
        "Paste Router / Firewall Log",
        height=160
    )

    if st.button("Analyze Log"):

        if log:

            low = log.lower()

            if "deny" in low or "blocked" in low:

                st.warning("Firewall access denial detected.")

                st.write("Recommendation: Review firewall policy and matched security rule.")

            elif "timeout" in low or "latency" in low:

                st.warning("Possible network connectivity issue.")

                st.write("Recommendation: Check WAN connectivity and packet loss.")

            else:

                st.info("Further investigation required.")

        else:

            st.error("Enter a log before analysis.")

    st.caption("Current analyzer is rule-based demonstration logic, not a connected LLM.")


# =========================================
# 8. TICKET MANAGEMENT
# =========================================

elif page == "Ticket Management":

    st.subheader("IT Network Incident Management")

    st.dataframe(
        pd.DataFrame(st.session_state.tickets),
        use_container_width=True
    )

    with st.expander("Create New Ticket"):

        issue = st.text_input("Incident Title")

        priority = st.selectbox(
            "Priority",
            ["Low", "Medium", "High", "Critical"]
        )

        if st.button("Create Ticket"):

            if issue.strip():

                number = 1001 + len(st.session_state.tickets)

                st.session_state.tickets.append({
                    "Ticket": "NET-" + str(number),
                    "Issue": issue,
                    "Priority": priority,
                    "Status": "Open"
                })

                st.success("Ticket created successfully.")
                st.rerun()

            else:
                st.error("Enter incident details.")


# =========================================
# 9. ILL BILLING
# =========================================

elif page == "ILL Billing & Invoices":

    st.subheader("Internet Leased Line Billing Management")

    st.markdown("### Vendor Invoice Records")

    st.dataframe(
        pd.DataFrame(st.session_state.invoices),
        use_container_width=True
    )

    st.markdown("### Add New Invoice")

    with st.form("invoice_form"):

        vendor = st.text_input("ISP Vendor")

        circuit = st.text_input("Circuit ID / Office")

        cycle = st.selectbox(
            "Payment Cycle",
            ["Monthly", "Quarterly", "Yearly"]
        )

        amount = st.number_input(
            "Invoice Amount (INR)",
            min_value=0.0
        )

        due = st.date_input(
            "Next Due Date",
            value=date.today() + timedelta(days=15)
        )

        invoice = st.file_uploader(
            "Upload Invoice PDF",
            type=["pdf"]
        )

        save = st.form_submit_button("Save Invoice")

        if save:

            if vendor.strip() and circuit.strip():

                st.session_state.invoices.append({
                    "Vendor": vendor,
                    "Cycle": cycle,
                    "Amount": amount,
                    "Due Date": due
                })

                st.success("Invoice record added.")

                if invoice:
                    st.info("Invoice selected. Permanent storage integration is pending.")

            else:
                st.error("Enter vendor and circuit details.")

    st.markdown("### Payment Reminder Schedule")

    st.write("• 15 days before due date - Reminder")
    st.write("• 7 days before due date - Reminder")
    st.write("• 3 days before due date - Urgent reminder")
    st.write("• Due date - Payment notification")
    st.write("• Overdue - Escalation notification")


# =========================================
# 10. REPORTS
# =========================================

elif page == "Reports":

    st.subheader("Network Analytics & Reports")

    report = pd.DataFrame([
        ["Bandwidth Utilization", "68.4%", "Normal"],
        ["Firewall Clients", "49 / 50", "Critical"],
        ["Network Uptime", "99.92%", "Normal"]
    ], columns=["Metric", "Value", "Status"])

    st.dataframe(report, use_container_width=True)

    st.download_button(
        "Download Report",
        report.to_csv(index=False),
        file_name="NETPULSE_Report.csv",
        mime="text/csv"
    )


# =========================================
# 11. USER MANAGEMENT
# =========================================

elif page == "User Management":

    st.subheader("User & Role Management")

    users = pd.DataFrame([
        ["Admin", "Full Access"],
        ["IT Support", "Network Management"],
        ["User", "View Access"]
    ], columns=["Role", "Permissions"])

    st.dataframe(users, use_container_width=True)

    st.info("Production role-based authorization will be connected to Microsoft Entra ID.")


# =========================================
# 12. SECURITY SETTINGS
# =========================================

elif page == "Security & Settings":

    st.subheader("Security & Integration Settings")

    st.markdown("### Identity Management")
    st.write("Planned identity provider: Microsoft Entra ID")

    st.markdown("### Notification Services")
    st.write("Planned email provider: Microsoft 365 Outlook")
    st.write("Planned collaboration provider: Microsoft Teams")

    st.markdown("### Firewall Integrations")

    st.write("- Fortinet")
    st.write("- Sophos")
    st.write("- Cisco")
    st.write("- TP-Link Omada")
    st.write("- Palo Alto")
    st.write("- MikroTik")

    st.warning(
        "Demonstration environment. Production deployment requires "
        "secure authentication, HTTPS, persistent database storage, "
        "audit logs and authorized API integrations."
    )


# =========================================
# FOOTER
# =========================================

st.divider()

st.markdown("""
<div style="text-align:center;color:#94A3B8;font-size:12px;">
NETPULSE AI | NETWORK INTELLIGENCE & SECURITY MANAGEMENT
<br><br>
VERSION 2.0 | DEMONSTRATION ENVIRONMENT
</div>
""", unsafe_allow_html=True)
