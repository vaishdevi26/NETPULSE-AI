
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date, timedelta

# =====================================================
# NETPULSE AI | ENTERPRISE NETWORK OPERATIONS PLATFORM
# =====================================================

st.set_page_config(
    page_title="NETPULSE AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- SESSION STATE ----------------

defaults = {
    "logged_in": False,
    "email": "",
    "role": "Admin",
    "tickets": [
        {"ID": "NET-1001", "Issue": "ILL bandwidth approaching threshold",
         "Priority": "High", "Status": "Open"},
        {"ID": "NET-1002", "Issue": "Firewall client capacity",
         "Priority": "Critical", "Status": "Open"},
        {"ID": "NET-1003", "Issue": "WAN latency spike",
         "Priority": "Medium", "Status": "Investigating"}
    ],
    "invoices": [
        {"Vendor": "Tata ILL", "Circuit": "Chennai",
         "Cycle": "Monthly", "Amount": 25000,
         "Due Date": date.today() + timedelta(days=15),
         "Status": "Upcoming"},
        {"Vendor": "ACT", "Circuit": "Bangalore",
         "Cycle": "Quarterly", "Amount": 45000,
         "Due Date": date.today() + timedelta(days=25),
         "Status": "Upcoming"},
        {"Vendor": "Airtel ILL", "Circuit": "Coimbatore",
         "Cycle": "Yearly", "Amount": 120000,
         "Due Date": date.today() + timedelta(days=40),
         "Status": "Upcoming"}
    ]
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------- THEME ----------------

st.markdown("""
<style>

.stApp {
    background: #0B1120;
    color: #E5E7EB;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

h1, h2, h3, h4 {
    color: #F8FAFC !important;
}

p, label, span {
    color: inherit;
}

[data-testid="stSidebar"] {
    background: #111C32;
    border-right: 1px solid #263650;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

[data-testid="stMetric"] {
    background: #17243A;
    border: 1px solid #293A56;
    border-radius: 12px;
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

div[data-testid="stForm"] {
    background: #17243A;
    border: 1px solid #344663;
    border-radius: 15px;
    padding: 24px;
}

input, textarea {
    background: #17243A !important;
    color: #FFFFFF !important;
    border-color: #43536F !important;
}

div[data-baseweb="select"] > div {
    background: #17243A !important;
    color: #FFFFFF !important;
    border-color: #43536F !important;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] button {
    background: #7655D9;
    color: white;
    border: 1px solid #7655D9;
    border-radius: 8px;
    font-weight: 600;
    min-height: 42px;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background: #9275EB;
    color: white;
}

[data-testid="stDataFrame"] {
    border: 1px solid #344663;
    border-radius: 10px;
}

hr {
    border-color: #293A56;
}

[data-testid="stFileUploader"] {
    background: #17243A;
    border: 1px dashed #536582;
    border-radius: 10px;
    padding: 12px;
}

.login-card {
    background: #17243A;
    border: 1px solid #344663;
    border-radius: 18px;
    padding: 28px;
}

.small-caption {
    color: #94A3B8;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------

def section_title(title, subtitle=None):
    st.subheader(title)
    if subtitle:
        st.caption(subtitle)


def show_table(data):
    st.dataframe(
        pd.DataFrame(data),
        use_container_width=True,
        hide_index=True
    )


def create_ticket(issue, priority):
    number = 1001 + len(st.session_state.tickets)
    st.session_state.tickets.append({
        "ID": f"NET-{number}",
        "Issue": issue,
        "Priority": priority,
        "Status": "Open"
    })


# =====================================================
# LOGIN PAGE
# =====================================================

if not st.session_state.logged_in:

    st.markdown("<br><br>", unsafe_allow_html=True)

    left, right = st.columns([1, 1], gap="large")

    with left:

        st.markdown("## 🛡️ NETPULSE AI")

        st.caption("NETWORK INTELLIGENCE PLATFORM")

        st.markdown("<br><br>", unsafe_allow_html=True)

        st.markdown("# Intelligent Networks.")
        st.markdown("# Smarter Security.")
        st.markdown("# Complete Control.")

        st.write(
            "A centralized platform for network monitoring, "
            "firewall management, AI analytics and IT operations."
        )

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown("**PLATFORM CAPABILITIES**")

        st.markdown("🟣 Real-time Network Monitoring")
        st.markdown("🟣 AI Bandwidth Forecasting")
        st.markdown("🟣 Firewall & Security Management")
        st.markdown("🟣 Network Anomaly Detection")
        st.markdown("🟣 ISP / ILL Billing Management")

        st.markdown("<br>", unsafe_allow_html=True)

        st.caption("NETWORK OPERATIONS CENTER | VERSION 3.0")

    with right:

        st.markdown(
            '<div class="login-card">',
            unsafe_allow_html=True
        )

        st.markdown("## Welcome Back")

        st.caption(
            "Sign in to access your Network Operations Center."
        )

        st.markdown("<br>", unsafe_allow_html=True)

        with st.form("login_form"):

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

            submit = st.form_submit_button(
                "SIGN IN  →",
                use_container_width=True
            )

            if submit:

                if email.strip() and password:

                    st.session_state.logged_in = True
                    st.session_state.email = email.strip()
                    st.session_state.role = role

                    st.rerun()

                else:

                    st.error(
                        "Please enter your email and password."
                    )

        st.markdown(
            "[Forgot Password?](https://passwordreset.microsoftonline.com/)"
        )

        st.caption("🔒 Authorized Personnel Only")

        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        st.caption(
            "NETPULSE AI | Network Security Center"
        )

    st.stop()


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.markdown("## 🛡️ NETPULSE AI")
st.sidebar.caption("NETWORK OPERATIONS CENTER")
st.sidebar.divider()

navigation = {
    "OVERVIEW": [
        "Dashboard",
        "Network Monitoring",
        "Bandwidth Forecast"
    ],
    "SECURITY": [
        "Firewall Monitoring",
        "Blocked Websites",
        "Anomaly Detection",
        "AI Log Analyst"
    ],
    "OPERATIONS": [
        "Ticket Management",
        "ILL Billing",
        "Reports"
    ],
    "ADMINISTRATION": [
        "User Management",
        "Settings"
    ]
}

pages = []

for group, items in navigation.items():
    st.sidebar.caption(group)
    for item in items:
        pages.append(item)

page = st.sidebar.radio(
    "Navigate",
    pages,
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.caption("SIGNED IN AS")
st.sidebar.write(st.session_state.email)
st.sidebar.caption("ROLE: " + st.session_state.role)

if st.sidebar.button("Sign Out", use_container_width=True):
    st.session_state.logged_in = False
    st.rerun()

st.sidebar.divider()
st.sidebar.caption("NETPULSE AI v3.0")
st.sidebar.caption("Demo environment")


# =====================================================
# MAIN HEADER
# =====================================================

st.markdown("## NETPULSE AI")

st.caption(
    "Network Intelligence & Security Management Platform"
)

st.divider()


# =====================================================
# 1. DASHBOARD
# =====================================================

if page == "Dashboard":

    section_title(
        "Executive Dashboard",
        "Live operational overview — demonstration data"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Bandwidth Usage", "68.4%", "+4.2%")
    c2.metric("Network Uptime", "99.92%")
    c3.metric("Active Anomalies", "04")
    c4.metric("Open Tickets", len(st.session_state.tickets))

    st.markdown("### Network Performance")

    traffic = pd.DataFrame({
        "Time": [
            "08:00", "09:00", "10:00", "11:00",
            "12:00", "13:00", "14:00", "15:00",
            "16:00", "17:00"
        ],
        "Bandwidth": [42, 48, 53, 49, 65, 61, 72, 68, 74, 68]
    })

    fig = px.area(
        traffic,
        x="Time",
        y="Bandwidth",
        title="Bandwidth Utilization (%)"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#17243A",
        font_color="#E5E7EB"
    )

    st.plotly_chart(fig, use_container_width=True)

    left, right = st.columns(2)

    with left:

        section_title("Infrastructure Health")

        st.success("Primary ILL — Operational")
        st.success("Firewall — Operational")
        st.success("Network connectivity — Operational")

    with right:

        section_title("Critical Alerts")

        st.error("Firewall client capacity: 49 / 50")
        st.warning("Bandwidth forecast approaching 80%")
        st.info("Blocked website events detected")


# =====================================================
# 2. NETWORK MONITORING
# =====================================================

elif page == "Network Monitoring":

    section_title(
        "Network Monitoring",
        "ISP connections and network performance"
    )

    a, b, c = st.columns(3)

    a.metric("Primary ILL", "Online")
    b.metric("Average Latency", "24 ms")
    c.metric("Packet Loss", "0.2%")

    network = [
        {"Location": "Chennai", "ISP": "Tata ILL",
         "Bandwidth": "100 Mbps", "IP": "192.168.1.1",
         "Status": "Online"},
        {"Location": "Bangalore", "ISP": "ACT",
         "Bandwidth": "200 Mbps", "IP": "192.168.2.1",
         "Status": "Online"},
        {"Location": "Coimbatore", "ISP": "Airtel",
         "Bandwidth": "100 Mbps", "IP": "192.168.3.1",
         "Status": "Online"},
        {"Location": "Kauvery", "ISP": "Tata ILL",
         "Bandwidth": "100 Mbps", "IP": "192.168.4.1",
         "Status": "Online"}
    ]

    show_table(network)

    st.info("Sample network records. Live monitoring requires SNMP or ISP integration.")


# =====================================================
# 3. BANDWIDTH FORECAST
# =====================================================

elif page == "Bandwidth Forecast":

    section_title(
        "AI Bandwidth Forecasting",
        "Historical utilization and upgrade planning"
    )

    a, b, c = st.columns(3)

    a.metric("Current Usage", "68.4%")
    b.metric("Forecast Peak", "86%")
    c.metric("Upgrade Threshold", "80%")

    forecast = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Usage": [48, 53, 58, 62, 72, 86]
    })

    fig = px.line(
        forecast,
        x="Month",
        y="Usage",
        markers=True,
        title="Illustrative Monthly Bandwidth Forecast"
    )

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0B1120",
        plot_bgcolor="#17243A",
        font_color="#E5E7EB"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.warning("Demo forecast: projected utilization exceeds the 80% threshold.")

    st.markdown("### Forecast Process")

    st.write("1. Collect daily SNMP / ILL measurements.")
    st.write("2. Validate historical bandwidth data.")
    st.write("3. Train Prophet or LSTM model.")
    st.write("4. Predict utilization for the coming month.")
    st.write("5. Send Outlook / Teams upgrade alerts.")

    st.caption("Chart values are illustrative, not trained-model predictions.")


# =====================================================
# 4. FIREWALL MONITORING
# =====================================================

elif page == "Firewall Monitoring":

    section_title(
        "Firewall Monitoring",
        "Vendor selection and client capacity management"
    )

    firewall = st.selectbox(
        "Firewall Vendor",
        [
            "Fortinet FortiGate",
            "Sophos",
            "Cisco",
            "Palo Alto",
            "TP-Link Omada",
            "MikroTik",
            "Other"
        ]
    )

    st.write("Selected vendor:", firewall)

    st.markdown("### Client Capacity")

    a, b = st.columns(2)

    with a:
        maximum = st.number_input(
            "Maximum Client Capacity",
            min_value=1,
            value=50
        )

    with b:
        connected = st.number_input(
            "Connected Clients",
            min_value=0,
            max_value=10000,
            value=49
        )

    remaining = maximum - connected

    x, y, z = st.columns(3)

    x.metric("Connected", connected)
    y.metric("Maximum", maximum)
    z.metric("Available Slots", remaining)

    st.progress(min(connected / maximum, 1.0))

    if remaining <= 1:
        st.error("CRITICAL: Firewall client capacity nearly reached.")
    elif remaining <= 5:
        st.warning("WARNING: Firewall client capacity approaching limit.")
    else:
        st.success("Firewall capacity normal.")

    st.markdown("### Firewall Alert Configuration")

    threshold = st.number_input(
        "Alert when remaining client slots reach",
        min_value=0,
        value=1
    )

    if remaining <= threshold:
        st.error("Alert condition matched. Email notification integration is pending.")

    st.info("Live firewall information requires authorized vendor API integration.")


# =====================================================
# 5. BLOCKED WEBSITES
# =====================================================

elif page == "Blocked Websites":

    section_title(
        "Blocked Website Monitoring",
        "Review firewall-denied access attempts"
    )

    events = pd.DataFrame([
        ["09:14", "192.168.1.105", "example-site.com", "Blocked"],
        ["09:22", "192.168.1.110", "social-site.com", "Blocked"],
        ["10:05", "192.168.1.115", "unknown-site.com", "Blocked"],
        ["10:41", "192.168.1.105", "example-site.com", "Blocked"]
    ], columns=[
        "Time", "Source IP", "Website", "Firewall Action"
    ])

    st.dataframe(events, use_container_width=True)

    st.markdown("### Search Access Events")

    search = st.text_input("Search by IP or website")

    if search:
        filtered = events[
            events.astype(str).apply(
                lambda col: col.str.contains(
                    search, case=False, na=False
                )
            ).any(axis=1)
        ]
        st.dataframe(filtered, use_container_width=True)

    st.info("Demo events. Real user identification requires firewall logs and authorized identity integration.")


# =====================================================
# 6. ANOMALY DETECTION
# =====================================================

elif page == "Anomaly Detection":

    section_title(
        "Network Anomaly Detection",
        "Unusual traffic and latency patterns"
    )

    anomalies = pd.DataFrame([
        ["192.168.1.105", "Latency Spike", "High", "Open"],
        ["192.168.1.110", "Traffic Spike", "Medium", "Review"],
        ["ILL-WAN-01", "Packet Loss", "High", "Open"],
        ["192.168.1.115", "DNS Request Burst", "Low", "Review"]
    ], columns=["Source", "Anomaly", "Severity", "Status"])

    st.dataframe(anomalies, use_container_width=True)

    st.markdown("### Planned Detection Engine")

    st.write("- Isolation Forest")
    st.write("- Autoencoder")
    st.write("- Historical traffic baseline")
    st.write("- Automatic incident generation")

    st.caption("Current anomaly records are sample data.")


# =====================================================
# 7. AI LOG ANALYST
# =====================================================

elif page == "AI Log Analyst":

    section_title(
        "AI Network Log Analyst",
        "Router, switch and firewall log investigation"
    )

    log = st.text_area(
        "Paste sanitized network log",
        height=180,
        placeholder="Paste router or firewall log here..."
    )

    if st.button("Analyze Log"):

        if log.strip():

            text = log.lower()

            if "deny" in text or "blocked" in text:
                st.warning("Firewall access denial detected.")
                st.write("Suggested review: Firewall policy, matched rule and repeated attempts.")

            elif "timeout" in text or "latency" in text:
                st.warning("Possible network connectivity issue.")
                st.write("Suggested review: WAN connectivity, packet loss and interface status.")

            elif "down" in text or "disconnect" in text:
                st.error("Possible link or interface failure.")
                st.write("Suggested review: Interface status, cable, power and upstream connectivity.")

            else:
                st.info("No matching demo rule. Further investigation required.")

        else:
            st.error("Enter a log first.")

    st.caption("Rule-based demo. No real LLM or automated remediation is connected.")


# =====================================================
# 8. TICKET MANAGEMENT
# =====================================================

elif page == "Ticket Management":

    section_title(
        "IT Incident Management",
        "Network and infrastructure issue tracking"
    )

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

        description = st.text_area("Incident Description")

        if st.button("Create Ticket"):

            if issue.strip():
                create_ticket(issue, priority)
                st.success("Ticket created successfully.")
                st.rerun()
            else:
                st.error("Incident title is required.")


# =====================================================
# 9. ILL BILLING
# =====================================================

elif page == "ILL Billing":

    section_title(
        "ILL Billing & Invoice Management",
        "Internet Leased Line vendor payments and renewals"
    )

    invoice_data = pd.DataFrame(st.session_state.invoices)

    st.dataframe(invoice_data, use_container_width=True)

    total = sum(item["Amount"] for item in st.session_state.invoices)

    a, b = st.columns(2)

    a.metric("Total Recorded Invoice Value", f"₹{total:,.2f}")
    b.metric("Invoice Records", len(st.session_state.invoices))

    st.markdown("### Add New Invoice")

    with st.form("invoice_form"):

        vendor = st.text_input("ISP Vendor Name")

        circuit = st.text_input("Circuit ID / Office Location")

        cycle = st.selectbox(
            "Billing Cycle",
            ["Monthly", "Quarterly", "Yearly"]
        )

        amount = st.number_input(
            "Invoice Amount (INR)",
            min_value=0.0,
            step=1000.0
        )

        due = st.date_input(
            "Next Payment Due Date",
            value=date.today() + timedelta(days=15)
        )

        uploaded_file = st.file_uploader(
            "Upload Invoice",
            type=["pdf", "png", "jpg", "jpeg"]
        )

        save = st.form_submit_button("Save Invoice")

        if save:

            if vendor.strip() and circuit.strip():

                st.session_state.invoices.append({
                    "Vendor": vendor,
                    "Circuit": circuit,
                    "Cycle": cycle,
                    "Amount": amount,
                    "Due Date": due,
                    "Status": "Upcoming"
                })

                st.success("Invoice details added.")

                if uploaded_file:
                    st.info("File received for this demo session. Permanent storage is not yet configured.")

                st.rerun()

            else:
                st.error("Enter vendor and circuit details.")

    st.markdown("### Payment Reminder Schedule")

    st.write("• 15 days before: Payment reminder")
    st.write("• 7 days before: Follow-up")
    st.write("• 3 days before: Urgent reminder")
    st.write("• Due date: Payment due notification")
    st.write("• Overdue: Escalation")

    st.caption("Automated email reminders and permanent invoice storage require backend integration.")


# =====================================================
# 10. REPORTS
# =====================================================

elif page == "Reports":

    section_title(
        "Network Reports",
        "Download operational reports"
    )

    report = pd.DataFrame([
        ["Bandwidth Utilization", "68.4%", "Normal"],
        ["Firewall Clients", "49 / 50", "Critical"],
        ["Network Uptime", "99.92%", "Normal"],
        ["Open Tickets", len(st.session_state.tickets), "Review"]
    ], columns=["Metric", "Value", "Status"])

    st.dataframe(report, use_container_width=True)

    st.download_button(
        "Download Report CSV",
        report.to_csv(index=False),
        file_name="NETPULSE_Report.csv",
        mime="text/csv"
    )


# =====================================================
# 11. USER MANAGEMENT
# =====================================================

elif page == "User Management":

    section_title(
        "User Management",
        "Application roles and access levels"
    )

    roles = pd.DataFrame([
        ["Admin", "Full administrative access"],
        ["IT Support", "Network and incident management"],
        ["User", "Read-only dashboard access"]
    ], columns=["Role", "Permissions"])

    st.dataframe(roles, use_container_width=True)

    st.info("Actual user provisioning and permissions must be implemented using server-side authorization and Microsoft Entra ID.")


# =====================================================
# 12. SETTINGS
# =====================================================

elif page == "Settings":

    section_title(
        "Application Settings",
        "Integration and security configuration"
    )

    st.markdown("### Identity Management")
    st.write("Planned provider: Microsoft Entra ID")

    st.markdown("### Notifications")
    st.write("Planned email: Microsoft 365 Outlook")
    st.write("Planned collaboration: Microsoft Teams")

    st.markdown("### Firewall Vendors")

    st.write("- Fortinet")
    st.write("- Sophos")
    st.write("- Cisco")
    st.write("- Palo Alto")
    st.write("- TP-Link Omada")
    st.write("- MikroTik")

    st.warning(
        "Demo environment. Production deployment requires "
        "secure authentication, HTTPS, persistent storage, "
        "audit logging and approved integrations."
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.caption(
    "NETPULSE AI | Network Intelligence & Security Management | "
    "Version 3.0 | Demo Environment"
)
