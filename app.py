
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="NETPULSE AI",
    page_icon="🛡️",
    layout="wide"
)

# Demo authentication
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown("<h1 style='text-align:center;color:#2563EB'>🛡️ NETPULSE AI</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align:center'>Network Intelligence & Security Center</h3>", unsafe_allow_html=True)

    with st.form("login"):
        email = st.text_input("Work Email")
        password = st.text_input("Password", type="password")
        role = st.selectbox("Access Role", ["Admin", "IT Support", "User"])
        submit = st.form_submit_button("Sign In", use_container_width=True)

        if submit:
            if email and password:
                st.session_state.logged_in = True
                st.session_state.role = role
                st.session_state.email = email
                st.rerun()
            else:
                st.error("Please enter email and password.")

    st.caption("Demo login only. Production authentication will use Microsoft Entra ID.")
    st.stop()

# Sidebar
st.sidebar.title("🛡️ NETPULSE AI")
st.sidebar.caption("Network Operations Center")
page = st.sidebar.radio("Navigation", [
    "Overview",
    "Bandwidth Forecast",
    "Firewall Monitoring",
    "Blocked Websites",
    "Anomaly Detection",
    "AI Log Analyst",
    "Ticket Management",
    "ILL Billing",
    "Security & Settings"
])

st.sidebar.divider()
st.sidebar.write("User:", st.session_state.email)
st.sidebar.write("Role:", st.session_state.role)

if st.sidebar.button("Sign Out"):
    st.session_state.logged_in = False
    st.rerun()

# Dashboard
st.title("NETPULSE AI")
st.caption("Intelligent Network Monitoring & Security Management")

if page == "Overview":
    st.subheader("Network Overview")

    a, b, c, d = st.columns(4)
    a.metric("Bandwidth Usage", "68.4%", "+4.2%")
    b.metric("Network Uptime", "99.92%")
    c.metric("Active Anomalies", "04")
    d.metric("Open Tickets", "07")

    st.subheader("Network Bandwidth Usage")

    chart = pd.DataFrame({
        "Hour": ["08:00", "09:00", "10:00", "11:00",
                 "12:00", "13:00", "14:00", "15:00",
                 "16:00", "17:00"],
        "Usage": [42, 48, 53, 49, 65, 61, 72, 68, 74, 68]
    })
    st.line_chart(chart.set_index("Hour"))

    st.subheader("System Status")
    st.success("Network monitoring: Demo data active")
    st.warning("Firewall client capacity approaching limit")

elif page == "Bandwidth Forecast":
    st.subheader("AI Bandwidth Forecasting")

    a, b, c = st.columns(3)
    a.metric("Current Usage", "68.4%")
    b.metric("Predicted Peak", "86%")
    c.metric("Upgrade Threshold", "80%")

    st.progress(0.684)
    st.warning("Demo prediction: Bandwidth may exceed 80%. Review upgrade requirements.")

elif page == "Firewall Monitoring":
    st.subheader("Firewall Monitoring")

    firewall = st.selectbox("Select Firewall", [
        "Fortinet FortiGate",
        "Sophos",
        "Cisco",
        "TP-Link Omada",
        "Palo Alto",
        "MikroTik",
        "Other"
    ])

    st.write("Selected:", firewall)

    maximum = st.number_input("Maximum Client Capacity", 1, 10000, 50)
    connected = st.number_input("Connected Clients", 0, 10000, 49)

    remaining = maximum - connected

    a, b, c = st.columns(3)
    a.metric("Connected", connected)
    b.metric("Maximum", maximum)
    c.metric("Available Slots", remaining)

    if remaining <= 1:
        st.error("ALERT: Firewall client capacity nearly reached!")
    else:
        st.success("Firewall capacity normal")

elif page == "Blocked Websites":
    st.subheader("Blocked Website Monitoring")

    data = pd.DataFrame([
        ["09:14", "192.168.1.105", "example-site.com", "Blocked"],
        ["09:22", "192.168.1.110", "social-site.com", "Blocked"],
        ["10:05", "192.168.1.115", "unknown-site.com", "Blocked"]
    ], columns=["Time", "Source IP", "Website", "Action"])

    st.dataframe(data, use_container_width=True)
    st.info("Sample firewall events. Real detection requires firewall log/API integration.")

elif page == "Anomaly Detection":
    st.subheader("Network Anomaly Detection")

    data = pd.DataFrame([
        ["192.168.1.105", "Latency Spike", "High"],
        ["192.168.1.110", "Traffic Spike", "Medium"],
        ["ILL-WAN-01", "Packet Loss", "High"]
    ], columns=["Source", "Anomaly", "Severity"])

    st.dataframe(data, use_container_width=True)

elif page == "AI Log Analyst":
    st.subheader("AI Network Log Analyst")

    log = st.text_area("Paste Router / Firewall Log")

    if st.button("Analyze Log"):
        if log:
            if "deny" in log.lower() or "blocked" in log.lower():
                st.warning("Possible firewall access denial detected.")
                st.write("Review firewall policy and matched security rule.")
            elif "timeout" in log.lower():
                st.warning("Possible connectivity issue detected.")
                st.write("Review latency, packet loss and WAN connectivity.")
            else:
                st.info("Log requires further investigation.")
        else:
            st.error("Please enter a log.")

    st.caption("Rule-based demonstration, not a connected LLM.")

elif page == "Ticket Management":
    st.subheader("Network Incident Management")

    tickets = pd.DataFrame([
        ["NET-1001", "ILL bandwidth high", "High", "Open"],
        ["NET-1002", "Firewall capacity warning", "High", "Open"],
        ["NET-1003", "Latency spike", "Medium", "Investigating"]
    ], columns=["Ticket ID", "Issue", "Priority", "Status"])

    st.dataframe(tickets, use_container_width=True)

elif page == "ILL Billing":
    st.subheader("ILL Vendor & Invoice Management")

    vendor = st.text_input("Vendor Name")
    circuit = st.text_input("Circuit ID / Office")
    cycle = st.selectbox("Billing Cycle", ["Monthly", "Quarterly", "Yearly"])
    amount = st.number_input("Invoice Amount (INR)", min_value=0.0)
    due = st.date_input("Next Payment Due Date")
    invoice = st.file_uploader("Upload Invoice", type=["pdf"])

    if st.button("Save Invoice Record"):
        if vendor and circuit:
            st.success("Demo invoice record received.")
        else:
            st.error("Enter vendor and circuit details.")

    st.info("Persistent invoice storage and reminders require database and email integration.")

elif page == "Security & Settings":
    st.subheader("Application Security & Configuration")

    st.write("User Roles")
    st.write("- Admin")
    st.write("- IT Support")
    st.write("- User")

    st.write("Email Provider: Microsoft 365 Outlook")
    st.write("Firewall Integrations: Multiple Vendors")
    st.write("Deployment: Streamlit Cloud")

    st.warning("Demo authentication only. Production deployment requires secure authentication, HTTPS, server-side authorization and audit logging.")

st.divider()
st.caption("NETPULSE AI | Network Intelligence & Security Management | Demo Version")
