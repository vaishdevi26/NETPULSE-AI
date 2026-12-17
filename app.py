
import streamlit as st
import pandas as pd
from datetime import date, timedelta

# ==========================================
# NETPULSE AI - NETWORK INTELLIGENCE PLATFORM
# ==========================================

st.set_page_config(
    page_title="NETPULSE AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- SESSION STATE ----------

defaults = {
    "logged_in": False,
    "email": "",
    "role": "Admin",
    "tickets": [
        {"ID": "NET-1001", "Issue": "ILL bandwidth high", "Priority": "High", "Status": "Open"},
        {"ID": "NET-1002", "Issue": "Firewall capacity warning", "Priority": "High", "Status": "Open"},
        {"ID": "NET-1003", "Issue": "WAN latency spike", "Priority": "Medium", "Status": "Investigating"}
    ],
    "invoices": [
        {"Vendor": "Tata ILL", "Cycle": "Monthly", "Amount": 25000,
         "Due Date": date.today() + timedelta(days=15), "Status": "Upcoming"},
        {"Vendor": "ACT", "Cycle": "Quarterly", "Amount": 45000,
         "Due Date": date.today() + timedelta(days=25), "Status": "Upcoming"},
        {"Vendor": "Airtel ILL", "Cycle": "Yearly", "Amount": 120000,
         "Due Date": date.today() + timedelta(days=40), "Status": "Upcoming"}
    ]
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------- PROFESSIONAL DESIGN ----------

st.markdown("""
<style>

.stApp {
    background-color: #F4F6FB;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background: #111B32;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E4E8F0;
    box-shadow: 0 2px 8px rgba(20,30,60,0.04);
}

div.stButton > button {
    border-radius: 9px;
    font-weight: 600;
}

h1, h2, h3 {
    color: #172554;
}

.login-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 20px;
    padding: 35px;
    box-shadow: 0 15px 45px rgba(0,0,0,0.12);
}

.login-brand {
    color: #FFFFFF;
    font-size: 38px;
    font-weight: 800;
    letter-spacing: 1px;
}

.login-subtitle {
    color: #A5B4CF;
    letter-spacing: 3px;
    font-size: 12px;
}

.login-heading {
    color: #FFFFFF;
    font-size: 34px;
    font-weight: 700;
}

.login-description {
    color: #CBD5E1;
    line-height: 1.8;
}

div[data-testid="stForm"] {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E5E7EB;
}

div[data-testid="stFormSubmitButton"] button {
    background: #6847D9;
    color: white;
    border: none;
    border-radius: 9px;
    min-height: 45px;
    font-weight: 700;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #5033B6;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIGN-IN PAGE
# ==========================================

if not st.session_state.logged_in:

    left, right = st.columns([1, 1.1], gap="large")

    with left:

        st.markdown(
            '<div style="padding:35px 10px;">'
            '<div class="login-brand">🛡️ NETPULSE AI</div>'
            '<div class="login-subtitle">NETWORK INTELLIGENCE PLATFORM</div>'
            '<br><br>'
            '<div class="login-heading">'
            'Your Network.<br>Your Intelligence.<br>One Platform.'
            '</div>'
            '<br>'
            '<div class="login-description">'
            'Monitor network performance, identify security threats, '
            'predict bandwidth requirements and manage your network '
            'infrastructure from one centralized platform.'
            '</div>'
            '<br>'
            '<p style="color:white;">✓ Network Monitoring</p>'
            '<p style="color:white;">✓ AI Bandwidth Forecasting</p>'
            '<p style="color:white;">✓ Firewall Security</p>'
            '<p style="color:white;">✓ ILL Billing Management</p>'
            '</div>',
            unsafe_allow_html=True
        )

    with right:

        st.markdown(
            '<div style="background:#FFFFFF; padding:28px; '
            'border-radius:20px; margin-top:25px; '
            'box-shadow:0 10px 35px rgba(0,0,0,0.12);">'
            '<h2 style="color:#172554;">Welcome Back</h2>'
            '<p style="color:#64748B;">'
            'Sign in to access your Network Operations Center.'
            '</p></div>',
            unsafe_allow_html=True
        )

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

            submitted = st.form_submit_button(
                "SIGN IN  →",
                use_container_width=True
            )

            if submitted:

                if email.strip() and password:

                    st.session_state.logged_in = True
                    st.session_state.email = email.strip()
                    st.session_state.role = role

                    st.rerun()

                else:
                    st.error("Please enter your email and password.")

        st.markdown(
            """
            <div style="text-align:right; margin-top:-5px;">
                <a href="https://passwordreset.microsoftonline.com/"
                   target="_blank"
                   style="color:#6847D9; text-decoration:none;
                   font-size:14px; font-weight:600;">
                   Forgot Password?
                </a>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.caption("🔒 Authorized access only")
        st.caption("NETPULSE AI | Network Security Center")

    st.stop()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("# 🛡️ NETPULSE AI")
st.sidebar.caption("NETWORK OPERATIONS CENTER")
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

page = st.sidebar.radio("MAIN MENU", pages)

st.sidebar.divider()

st.sidebar.write("Logged in:")
st.sidebar.caption(st.session_state.email)
st.sidebar.write("Role: " + st.session_state.role)

if st.sidebar.button("Sign Out", use_container_width=True):
    st.session_state.logged_in = False
    st.rerun()

st.sidebar.divider()
st.sidebar.caption("NETPULSE AI v1.0 | Demo Environment")


# ==========================================
# HEADER
# ==========================================

st.title("NETPULSE AI")
st.caption("Network Intelligence & Security Management Platform")

st.divider()


# ==========================================
# 1. OVERVIEW
# ==========================================

if page == "Overview":

    st.subheader("Network Operations Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Bandwidth Usage", "68.4%", "+4.2%")
    c2.metric("Network Uptime", "99.92%")
    c3.metric("Active Anomalies", "04")
    c4.metric("Open Tickets", len(st.session_state.tickets))

    st.subheader("Bandwidth Utilization")

    chart = pd.DataFrame({
        "Time": [
            "08:00", "09:00", "10:00", "11:00",
            "12:00", "13:00", "14:00", "15:00",
            "16:00", "17:00"
        ],
        "Usage": [42, 48, 53, 49, 65, 61, 72, 68, 74, 68]
    })

    st.line_chart(chart.set_index("Time"))

    left, right = st.columns(2)

    with left:
        st.subheader("Network Status")
        st.success("Primary ILL connection: Operational")
        st.success("Firewall: Operational")
        st.warning("Client capacity approaching limit")

    with right:
        st.subheader("AI Alerts")
        st.warning("Bandwidth forecast: 86% next month")
        st.error("Firewall capacity: 49 / 50 clients")
        st.info("Three blocked website events detected")


# ==========================================
# 2. NETWORK MONITORING
# ==========================================

elif page == "Network Monitoring":

    st.subheader("Network Monitoring")

    a, b, c = st.columns(3)

    a.metric("Primary ILL", "Online")
    b.metric("Latency", "24 ms")
    c.metric("Packet Loss", "0.2%")

    data = pd.DataFrame([
        ["Chennai Office", "Tata ILL", "100 Mbps", "Online"],
        ["Bangalore Office", "ACT", "200 Mbps", "Online"],
        ["Coimbatore Office", "Airtel", "100 Mbps", "Online"]
    ], columns=["Location", "ISP", "Bandwidth", "Status"])

    st.dataframe(data, use_container_width=True)


# ==========================================
# 3. BANDWIDTH FORECAST
# ==========================================

elif page == "Bandwidth Forecast":

    st.subheader("AI Bandwidth Forecasting")

    a, b, c = st.columns(3)

    a.metric("Current Usage", "68.4%")
    b.metric("Predicted Usage", "86%")
    c.metric("Upgrade Threshold", "80%")

    st.progress(0.684)

    st.warning(
        "Forecast demonstration: predicted utilization may exceed "
        "the configured 80% threshold."
    )

    st.write("Forecast workflow:")
    st.write("1. Collect daily SNMP bandwidth measurements.")
    st.write("2. Validate historical traffic.")
    st.write("3. Train forecasting model.")
    st.write("4. Generate monthly predictions.")
    st.write("5. Notify IT Support through Outlook.")

    st.caption("Current forecast uses sample data, not a trained model.")


# ==========================================
# 4. FIREWALL MONITORING
# ==========================================

elif page == "Firewall Monitoring":

    st.subheader("Firewall Monitoring")

    firewall = st.selectbox(
        "Firewall Vendor",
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

    st.subheader("Client Capacity Monitoring")

    maximum = st.number_input(
        "Configured Maximum Clients",
        min_value=1,
        max_value=10000,
        value=50
    )

    connected = st.number_input(
        "Current Connected Clients",
        min_value=0,
        max_value=10000,
        value=49
    )

    remaining = maximum - connected

    a, b, c = st.columns(3)

    a.metric("Connected Clients", connected)
    b.metric("Maximum Capacity", maximum)
    c.metric("Available Slots", remaining)

    st.progress(min(connected / maximum, 1.0))

    if remaining <= 1:
        st.error(
            "CRITICAL: Firewall client capacity is nearly full. "
            "Outlook alert should be generated."
        )

    elif remaining <= 5:
        st.warning("WARNING: Firewall client capacity is approaching its limit.")

    else:
        st.success("Firewall client capacity is normal.")


# ==========================================
# 5. BLOCKED WEBSITE MONITORING
# ==========================================

elif page == "Blocked Websites":

    st.subheader("Blocked Website Access Monitoring")

    data = pd.DataFrame([
        ["09:14", "192.168.1.105", "example-site.com", "Blocked"],
        ["09:22", "192.168.1.110", "social-site.com", "Blocked"],
        ["10:05", "192.168.1.115", "unknown-site.com", "Blocked"],
        ["10:41", "192.168.1.105", "example-site.com", "Blocked"]
    ], columns=[
        "Time", "Source IP", "Website", "Firewall Action"
    ])

    st.dataframe(data, use_container_width=True)

    st.info(
        "These are sample firewall events. Actual website detection "
        "requires firewall log or API integration."
    )


# ==========================================
# 6. ANOMALY DETECTION
# ==========================================

elif page == "Anomaly Detection":

    st.subheader("Network Anomaly Detection")

    data = pd.DataFrame([
        ["192.168.1.105", "Latency Spike", "High", "Open"],
        ["192.168.1.110", "Traffic Spike", "Medium", "Review"],
        ["ILL-WAN-01", "Packet Loss", "High", "Open"],
        ["192.168.1.115", "DNS Request Burst", "Low", "Review"]
    ], columns=[
        "Source", "Anomaly", "Severity", "Status"
    ])

    st.dataframe(data, use_container_width=True)

    st.info("Isolation Forest integration will be added to the next development stage.")


# ==========================================
# 7. AI LOG ANALYST
# ==========================================

elif page == "AI Log Analyst":

    st.subheader("AI Router & Firewall Log Analyst")

    log = st.text_area(
        "Paste Router / Firewall Log",
        height=150,
        placeholder="Paste sanitized network log here..."
    )

    if st.button("Analyze Log"):

        if log:

            low = log.lower()

            if "deny" in low or "blocked" in low:

                st.warning("Firewall access denial detected.")

                st.write(
                    "Recommendation: Review firewall policy, "
                    "matched rule and repeated access attempts."
                )

            elif "timeout" in low or "latency" in low:

                st.warning("Possible network connectivity issue.")

                st.write(
                    "Recommendation: Check WAN connectivity, "
                    "packet loss and router interface status."
                )

            else:

                st.info("Log requires further investigation.")

        else:

            st.error("Please enter a log.")

    st.caption("Rule-based demo analysis. No real LLM is connected yet.")


# ==========================================
# 8. TICKET MANAGEMENT
# ==========================================

elif page == "Ticket Management":

    st.subheader("Network Incident & Ticket Management")

    st.dataframe(
        pd.DataFrame(st.session_state.tickets),
        use_container_width=True
    )

    with st.expander("Create New Ticket"):

        title = st.text_input("Incident Title")

        priority = st.selectbox(
            "Priority",
            ["Low", "Medium", "High", "Critical"]
        )

        description = st.text_area("Description")

        if st.button("Create Ticket"):

            if title.strip():

                new_id = "NET-" + str(1001 + len(st.session_state.tickets))

                st.session_state.tickets.append({
                    "ID": new_id,
                    "Issue": title,
                    "Priority": priority,
                    "Status": "Open"
                })

                st.success("Ticket created: " + new_id)
                st.rerun()

            else:
                st.error("Enter an incident title.")


# ==========================================
# 9. ILL BILLING & INVOICES
# ==========================================

elif page == "ILL Billing & Invoices":

    st.subheader("ISP / ILL Billing Management")

    st.dataframe(
        pd.DataFrame(st.session_state.invoices),
        use_container_width=True
    )

    st.subheader("Add New ILL Invoice")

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

        invoice = st.file_uploader(
            "Upload Invoice PDF",
            type=["pdf"]
        )

        save = st.form_submit_button("Save Invoice Record")

        if save:

            if vendor.strip() and circuit.strip():

                st.session_state.invoices.append({
                    "Vendor": vendor,
                    "Cycle": cycle,
                    "Amount": amount,
                    "Due Date": due,
                    "Status": "Upcoming"
                })

                st.success(
                    "Invoice record added for " + vendor
                )

                if invoice:
                    st.info(
                        "Invoice selected. Permanent file storage "
                        "will be implemented separately."
                    )

            else:

                st.error("Vendor and circuit details are required.")

    st.subheader("Payment Reminder Policy")

    st.write("- 15 days before: Upcoming payment reminder")
    st.write("- 7 days before: Payment reminder")
    st.write("- 3 days before: Urgent reminder")
    st.write("- Due date: Payment due notification")
    st.write("- After due date: Overdue notification")


# ==========================================
# 10. REPORTS
# ==========================================

elif page == "Reports":

    st.subheader("Network Performance Reports")

    st.write("Available report categories:")

    st.write("1. Monthly bandwidth utilization")
    st.write("2. Firewall blocked website report")
    st.write("3. Network anomaly report")
    st.write("4. ILL billing report")
    st.write("5. Incident and ticket report")

    report = pd.DataFrame([
        ["Bandwidth", "68.4%", "Normal"],
        ["Firewall Clients", "49 / 50", "Critical"],
        ["Network Uptime", "99.92%", "Normal"]
    ], columns=["Metric", "Value", "Status"])

    st.dataframe(report, use_container_width=True)

    st.download_button(
        "Download Network Report CSV",
        report.to_csv(index=False),
        file_name="NETPULSE_Network_Report.csv",
        mime="text/csv"
    )


# ==========================================
# 11. USER MANAGEMENT
# ==========================================

elif page == "User Management":

    st.subheader("User & Role Management")

    users = pd.DataFrame([
        ["Admin", "Full Access"],
        ["IT Support", "Network Management"],
        ["User", "View Access"]
    ], columns=["Role", "Permission"])

    st.dataframe(users, use_container_width=True)

    st.info(
        "Actual user creation and server-side role permissions "
        "will be implemented with Microsoft Entra ID."
    )


# ==========================================
# 12. SECURITY & SETTINGS
# ==========================================

elif page == "Security & Settings":

    st.subheader("Security & Application Configuration")

    st.write("Authentication: Demo login")
    st.write("Planned identity provider: Microsoft Entra ID")
    st.write("Notification provider: Microsoft 365 Outlook")

    st.write("Firewall integrations:")

    st.write("- Fortinet")
    st.write("- Sophos")
    st.write("- Cisco")
    st.write("- TP-Link Omada")
    st.write("- Palo Alto")
    st.write("- MikroTik")

    st.warning(
        "This is a demonstration application. "
        "Production use requires real authentication, "
        "HTTPS, persistent database storage, access controls, "
        "audit logs and secure integrations."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "NETPULSE AI | Network Intelligence & Security Management | "
    "Version 1.0 | Demonstration Environment"
)

