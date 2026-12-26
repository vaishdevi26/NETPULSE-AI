import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import date, datetime, timedelta
import hmac
import html

st.set_page_config(page_title="NETPULSE AI | Network Operations Center", page_icon="🛡️", layout="wide")

# Demo application: sample data only. No live network/firewall/Microsoft 365 connection.
# Add credentials in Streamlit Cloud -> Manage app -> Settings -> Secrets:
# [users]
# "admin@yourcompany.com" = { password = "ChangeThisPassword!", role = "Admin" }
# "itsupport@yourcompany.com" = { password = "ChangeThisPassword!", role = "IT Support" }

for k, v in {
    "authenticated": False, "user_email": "", "user_role": "",
    "theme": "Dark", "page": "Overview",
    "firewall_limit": 50, "firewall_clients": 49,
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

if "firewall_events" not in st.session_state:
    st.session_state.firewall_events = pd.DataFrame([
        {"Time":"09:12","User":"user01","Website":"social.example","Action":"Blocked","Policy":"Social Media"},
        {"Time":"09:18","User":"user14","Website":"streaming.example","Action":"Blocked","Policy":"Streaming"},
        {"Time":"09:43","User":"user07","Website":"unknown-login.example","Action":"Blocked","Policy":"Uncategorized"},
        {"Time":"10:05","User":"user21","Website":"drive.example","Action":"Allowed","Policy":"Business Tools"},
    ])
if "tickets" not in st.session_state:
    st.session_state.tickets = pd.DataFrame([
        {"ID":"INC-1042","Title":"High latency - Chennai ILL","Priority":"High","Status":"Open","Owner":"Network Team"},
        {"ID":"INC-1041","Title":"Firewall client threshold nearing limit","Priority":"Medium","Status":"In Progress","Owner":"IT Support"},
        {"ID":"INC-1040","Title":"AP connectivity check","Priority":"Low","Status":"Closed","Owner":"IT Support"},
    ])
if "invoices" not in st.session_state:
    st.session_state.invoices = pd.DataFrame([
        {"Provider":"Tata Communications","Circuit":"CHN-ILL-001","Cycle":"Monthly","Amount (₹)":45000,"Last Paid":date.today()-timedelta(days=20),"Next Due":date.today()+timedelta(days=10)},
        {"Provider":"ACT Fibernet","Circuit":"BLR-ILL-002","Cycle":"Quarterly","Amount (₹)":90000,"Last Paid":date.today()-timedelta(days=75),"Next Due":date.today()+timedelta(days=15)},
        {"Provider":"Hathway","Circuit":"CHN-ILL-003","Cycle":"Yearly","Amount (₹)":120000,"Last Paid":date.today()-timedelta(days=350),"Next Due":date.today()+timedelta(days=15)},
    ])


# Broadband / ILL circuit inventory and second-level monitoring event history.
if "circuits" not in st.session_state:
    st.session_state.circuits = pd.DataFrame([
        {"Circuit ID":"CHN-BB-001","Location":"Chennai Office","Connection":"Broadband","Provider":"ACT Fibernet","Plan":"300 Mbps","Download (Mbps)":278,"Upload (Mbps)":286,"Status":"Healthy","WAN IP":"203.0.113.10","SLA (%)":99.5},
        {"Circuit ID":"CHN-ILL-001","Location":"Chennai Office","Connection":"ILL","Provider":"Tata Communications","Plan":"100 Mbps Dedicated","Download (Mbps)":96,"Upload (Mbps)":98,"Status":"Healthy","WAN IP":"198.51.100.10","SLA (%)":99.9},
        {"Circuit ID":"BLR-BB-002","Location":"Bengaluru Office","Connection":"Broadband","Provider":"ACT Fibernet","Plan":"200 Mbps","Download (Mbps)":182,"Upload (Mbps)":176,"Status":"Weak","WAN IP":"203.0.113.22","SLA (%)":99.5},
        {"Circuit ID":"CBE-ILL-004","Location":"Coimbatore Office","Connection":"ILL","Provider":"Tata Communications","Plan":"50 Mbps Dedicated","Download (Mbps)":0,"Upload (Mbps)":0,"Status":"Down","WAN IP":"198.51.100.44","SLA (%)":99.9},
    ])
if "network_events" not in st.session_state:
    st.session_state.network_events = pd.DataFrame([
        {"Event ID":"NET-0001","Timestamp":"2026-12-17 08:42:13","Circuit ID":"BLR-BB-002","Location":"Bengaluru Office","Event":"Weak","Latency (ms)":184,"Packet Loss (%)":8.2,"Download (Mbps)":42,"Upload (Mbps)":31,"Duration (seconds)":420,"Root Cause":"High latency and packet loss observed","Resolution":"Check Wi-Fi/AP load, router WAN interface and ISP line quality.","Status":"Open"},
        {"Event ID":"NET-0002","Timestamp":"2026-12-17 07:16:05","Circuit ID":"CBE-ILL-004","Location":"Coimbatore Office","Event":"Down","Latency (ms)":0,"Packet Loss (%)":100,"Download (Mbps)":0,"Upload (Mbps)":0,"Duration (seconds)":1260,"Root Cause":"No response from monitored gateway","Resolution":"Check power, ONT/modem, router interface, fibre handoff and ISP outage status.","Status":"Resolved"},
        {"Event ID":"NET-0003","Timestamp":"2026-12-16 18:05:44","Circuit ID":"CHN-ILL-001","Location":"Chennai Office","Event":"Recovered","Latency (ms)":29,"Packet Loss (%)":0.1,"Download (Mbps)":95,"Upload (Mbps)":97,"Duration (seconds)":95,"Root Cause":"Transient packet loss cleared","Resolution":"Link recovered; verify stability for 10-15 minutes and retain ISP ticket reference.","Status":"Closed"},
    ])

def colors():
    if st.session_state.theme == "Dark":
        return dict(bg="#0B1020", panel="#111A2E", panel2="#1B2942", text="#F4F7FC",
                    muted="#A7B3C8", border="#2A3852", accent="#7658F5",
                    green="#20C997", input="#17233A", chart="#A78BFA")
    return dict(bg="#F3F5FA", panel="#FFFFFF", panel2="#EEF1F8", text="#172033",
                muted="#64748B", border="#DCE2EC", accent="#6941C6",
                green="#0F9D78", input="#FFFFFF", chart="#6941C6")

C = colors()
st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {{
  --np-bg: {C['bg']};
  --np-panel: {C['panel']};
  --np-panel2: {C['panel2']};
  --np-text: {C['text']};
  --np-muted: {C['muted']};
  --np-border: {C['border']};
  --np-accent: {C['accent']};
  --np-input: {C['input']};
}}
html, body, [class*="css"] {{ font-family: 'DM Sans', sans-serif; }}
.stApp, [data-testid="stAppViewContainer"] {{
  background: var(--np-bg) !important;
  color: var(--np-text) !important;
}}
[data-testid="stHeader"] {{ background: transparent !important; }}
.block-container {{
  max-width: 1500px;
  padding: 1.25rem 2rem 3rem 2rem;
}}
h1, h2, h3, h4, p, label, [data-testid="stMarkdownContainer"] {{
  color: var(--np-text);
}}
[data-testid="stSidebar"] {{
  background: var(--np-panel) !important;
  border-right: 1px solid var(--np-border);
}}
[data-testid="stSidebar"] * {{ color: var(--np-text); }}

.np-brand {{
  display:flex; align-items:center; gap:12px;
  font-size:26px; font-weight:800; letter-spacing:1px;
  color:var(--np-text);
}}
.np-shield {{
  display:inline-flex; align-items:center; justify-content:center;
  width:48px; height:48px; border-radius:15px;
  background:linear-gradient(135deg,#7061FA,#14C9A0);
  color:#fff !important; font-size:25px;
}}
.np-kicker {{
  color:var(--np-muted) !important; font-size:11px;
  letter-spacing:4px; margin-top:8px;
}}
.np-hero {{
  font-size:clamp(30px,3.2vw,48px); font-weight:800;
  line-height:1.18; letter-spacing:-1.4px;
  color:var(--np-text);
}}
.np-gradient {{
  background:linear-gradient(90deg,#927CFF,#20C997);
  -webkit-background-clip:text; background-clip:text;
  -webkit-text-fill-color:transparent;
}}
.np-feature {{
  background:var(--np-panel); color:var(--np-text);
  border:1px solid var(--np-border); padding:15px;
  border-radius:13px; min-height:65px;
  font-size:13px; font-weight:600;
}}
.np-card,.np-metric {{
  background:var(--np-panel); border:1px solid var(--np-border);
  border-radius:16px; padding:18px;
}}
.np-metric-label {{
  color:var(--np-muted); font-size:12px;
  text-transform:uppercase; letter-spacing:1px;
}}
.np-metric-value {{
  color:var(--np-text); font-size:28px;
  font-weight:800; margin-top:7px;
}}
.np-muted {{ color:var(--np-muted) !important; }}
.np-pill {{
  display:inline-block; padding:5px 10px; border-radius:20px;
  background:rgba(32,201,151,.13); color:#20C997 !important;
  font-size:11px; font-weight:700;
}}

/* Inputs: style both the Streamlit wrapper and the actual editable control.
   This prevents the white BaseWeb wrapper showing around dark-mode fields. */
[data-testid="stTextInput"] [data-baseweb="input"],
[data-testid="stNumberInput"] [data-baseweb="input"],
[data-testid="stDateInput"] [data-baseweb="input"],
[data-testid="stTextArea"] [data-baseweb="textarea"],
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div {{
  background:var(--np-input) !important;
  border:1px solid var(--np-border) !important;
  border-radius:11px !important;
  box-shadow:none !important;
}}
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stSelectbox"] input,
[data-testid="stMultiSelect"] input {{
  background:transparent !important;
  color:var(--np-text) !important;
  -webkit-text-fill-color:var(--np-text) !important;
  caret-color:var(--np-text) !important;
}}
[data-testid="stTextInput"] input::placeholder,
[data-testid="stTextArea"] textarea::placeholder {{
  color:var(--np-muted) !important;
  -webkit-text-fill-color:var(--np-muted) !important;
  opacity:.85;
}}
[data-testid="stTextInput"] label,
[data-testid="stNumberInput"] label,
[data-testid="stDateInput"] label,
[data-testid="stTextArea"] label,
[data-testid="stSelectbox"] label,
[data-testid="stRadio"] label {{
  color:var(--np-text) !important; font-weight:600;
}}
[data-testid="stSelectbox"] [data-baseweb="select"] *,
[data-testid="stMultiSelect"] [data-baseweb="select"] * {{
  color:var(--np-text) !important;
}}
[data-baseweb="popover"], [data-baseweb="menu"] {{
  background:var(--np-panel) !important;
}}
[data-baseweb="menu"] * {{ color:var(--np-text) !important; }}

/* Buttons and form surfaces */
.stButton button, .stFormSubmitButton button {{
  border-radius:11px !important; font-weight:700 !important;
  min-height:44px; transition:filter .15s ease, transform .15s ease;
}}
.stButton button[kind="primary"], .stFormSubmitButton button {{
  background:var(--np-accent) !important;
  color:#fff !important; border:0 !important;
}}
.stButton button:hover, .stFormSubmitButton button:hover {{
  filter:brightness(1.08);
}}
[data-testid="stForm"] {{
  border-color:var(--np-border) !important;
  background:transparent;
}}
div[data-testid="stMetric"] {{
  background:var(--np-panel); border:1px solid var(--np-border);
  padding:14px; border-radius:14px;
}}
div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
  color:var(--np-text) !important;
}}
hr {{ border-color:var(--np-border) !important; }}
a {{ color:{'#A995FF' if st.session_state.theme == 'Dark' else '#4F35A8'} !important; }}
[data-testid="stCaptionContainer"] {{ color:var(--np-muted) !important; }}

/* Login page spacing and responsive behaviour */
.np-login-left {{ padding:2.2rem .8rem 1rem .4rem; }}
.np-login-right {{ padding-top:1.3rem; }}
.np-login-subtitle {{ color:var(--np-muted) !important; font-size:16px; line-height:1.7; }}
.np-login-note {{ color:var(--np-muted) !important; text-align:center; font-size:12px; line-height:1.8; }}
@media (max-width: 900px) {{
  .block-container {{ padding:1rem 1rem 2rem 1rem; }}
  .np-login-left {{ padding:1rem .2rem .5rem .2rem; }}
  .np-hero {{ font-size:clamp(29px,6vw,40px); }}
}}
</style>
""", unsafe_allow_html=True)

def metric(label, value, note=""):
    st.markdown(f"<div class='np-metric'><div class='np-metric-label'>{html.escape(str(label))}</div><div class='np-metric-value'>{html.escape(str(value))}</div><div class='np-muted' style='font-size:12px;margin-top:4px'>{html.escape(str(note))}</div></div>", unsafe_allow_html=True)

def chart_line(df, x, y, title, threshold=None):
    fig = px.line(df, x=x, y=y, markers=True, title=title)
    fig.update_traces(line=dict(color=C["chart"], width=3), marker=dict(size=6))
    if threshold is not None:
        fig.add_hline(y=threshold, line_dash="dash", line_color="#EF6464", annotation_text=f"Alert {threshold}%")
    fig.update_layout(paper_bgcolor=C["panel"], plot_bgcolor=C["panel"], font_color=C["text"],
                      margin=dict(l=10,r=10,t=45,b=10), xaxis_gridcolor=C["border"], yaxis_gridcolor=C["border"])
    st.plotly_chart(fig, use_container_width=True)

def add_ticket(title, priority="Medium", owner="IT Support"):
    n = 1043 + len(st.session_state.tickets)
    row = pd.DataFrame([{"ID":f"INC-{n}","Title":title,"Priority":priority,"Status":"Open","Owner":owner}])
    st.session_state.tickets = pd.concat([st.session_state.tickets,row],ignore_index=True)

def login():
    # Theme control remains at the top-right and reruns with the selected palette.
    _, theme_right = st.columns([7, 2])
    with theme_right:
        selected_theme = st.radio(
            "Theme", ["Dark", "Light"], horizontal=True,
            label_visibility="collapsed",
            index=0 if st.session_state.theme == "Dark" else 1,
            key="login_theme",
        )
        if selected_theme != st.session_state.theme:
            st.session_state.theme = selected_theme
            st.rerun()

    left, right = st.columns([1.08, 0.92], gap="large")

    with left:
        st.markdown("""
        <div class="np-login-left">
          <div class="np-brand">
            <span class="np-shield">♢</span>
            <span>NETPULSE <span class="np-gradient">AI</span></span>
          </div>
          <div class="np-kicker">NETWORK INTELLIGENCE PLATFORM</div>
          <div style="height:52px"></div>
          <div class="np-hero">
            Intelligent Networks.<br>
            <span class="np-gradient">Smarter Security.</span><br>
            Complete Control.
          </div>
          <div class="np-login-subtitle" style="max-width:650px;margin-top:22px">
            A unified network operations platform to monitor infrastructure,
            detect security events, forecast bandwidth demand and simplify
            enterprise IT administration.
          </div>
        </div>
        """, unsafe_allow_html=True)

        feature_cols = st.columns(2, gap="medium")
        features = [
            "◉  Real-time Network Monitoring",
            "◈  AI Bandwidth Forecasting",
            "⛨  Firewall & Website Monitoring",
            "⌁  Network Anomaly Detection",
            "▤  ILL Billing & Invoice Tracking",
            "✚  Microsoft 365 & IT Support",
        ]
        for i, feature in enumerate(features):
            with feature_cols[i % 2]:
                st.markdown(
                    f"<div class='np-feature'>{html.escape(feature)}</div>",
                    unsafe_allow_html=True,
                )
                st.write("")

    with right:
        st.markdown('<div class="np-login-right"></div>', unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown(
                "<div style='font-size:34px;font-weight:800;color:var(--np-text)'>Sign in</div>"
                "<div class='np-login-subtitle' style='margin:4px 0 22px'>"
                "Access your Network Operations Center.</div>",
                unsafe_allow_html=True,
            )
            with st.form("signin", clear_on_submit=False):
                email = st.text_input(
                    "E-mail Address", placeholder="name@company.com",
                    autocomplete="email",
                )
                password = st.text_input(
                    "Password", placeholder="Enter your password",
                    type="password", autocomplete="current-password",
                )
                submitted = st.form_submit_button(
                    "AUTHORIZE LOGIN  →", use_container_width=True, type="primary",
                )

            st.markdown(
                "<div style='text-align:right;margin-top:12px'>"
                "<a href='https://passwordreset.microsoftonline.com/' target='_blank' "
                "rel='noopener noreferrer'>Forgot Password?</a></div>",
                unsafe_allow_html=True,
            )
            st.divider()
            st.markdown(
                "<div class='np-login-note'>"
                "🔒 Secure Enterprise Access<br><br>"
                "Authorized personnel only.</div>",
                unsafe_allow_html=True,
            )

            if submitted:
                users = st.secrets.get("users", {})
                account = users.get(email.strip().lower())
                if not email.strip() or not password:
                    st.error("Enter your work email and password.")
                elif account and hmac.compare_digest(
                    password, str(account.get("password", ""))
                ):
                    st.session_state.authenticated = True
                    st.session_state.user_email = email.strip().lower()
                    st.session_state.user_role = str(account.get("role", "User"))
                    st.rerun()
                else:
                    st.error(
                        "Invalid credentials. Check the users section in Streamlit Secrets."
                    )

        st.caption("NETPULSE AI · Network Intelligence Platform · Demo environment")

PAGES=["Overview","Network Monitoring","Broadband & ILL Circuits","Network Health & Downtime",
       "Bandwidth Forecasting","Firewall Security","Anomaly Detection","ILL Billing & Invoices",
       "Log Intelligence","Microsoft 365 & IT Support","Tickets & Reports","Data Export"]

def sidebar():
    with st.sidebar:
        st.markdown("<div class='np-brand' style='font-size:20px'><span class='np-shield' style='width:38px;height:38px'>♢</span>NETPULSE <span class='np-gradient'>AI</span></div><div class='np-kicker' style='letter-spacing:2px'>NETWORK OPERATIONS CENTER</div>",unsafe_allow_html=True)
        st.write("")
        st.caption(st.session_state.user_email)
        st.caption("Role: "+st.session_state.user_role)
        st.divider()
        st.session_state.page=st.radio("NAVIGATION",PAGES,index=PAGES.index(st.session_state.page))
        t=st.radio("APPEARANCE",["Dark","Light"],horizontal=True,index=0 if st.session_state.theme=="Dark" else 1)
        if t!=st.session_state.theme:
            st.session_state.theme=t
            st.rerun()
        st.caption("Sample data · Demo environment")
        if st.button("Sign out",use_container_width=True):
            st.session_state.authenticated=False
            st.session_state.user_email=""
            st.session_state.user_role=""
            st.rerun()

def header():
    x,y=st.columns([5,1])
    with x:
        st.title("NETPULSE AI")
        st.caption("Network Intelligence & Security Center")
    with y:
        st.markdown("<div style='padding-top:18px;text-align:right'><span class='np-pill'>● DEMO ONLINE</span></div>",unsafe_allow_html=True)
    st.divider()

def overview():
    st.subheader("Operations overview")
    st.caption("Illustrative metrics generated from sample data.")
    cols=st.columns(4)
    vals=[("Network uptime","99.92%","Last 30 days"),("ILL utilization","68.4%","Across sample links"),
          ("Firewall clients",f"{st.session_state.firewall_clients}/{st.session_state.firewall_limit}","Configured limit"),
          ("Open tickets",int((st.session_state.tickets.Status!="Closed").sum()),"Needs attention")]
    for col,(label,value,note) in zip(cols,vals):
        with col: metric(label,value,note)
    st.write("")
    x,y=st.columns([1.5,1])
    with x:
        d=pd.date_range(end=pd.Timestamp.today(),periods=14)
        df=pd.DataFrame({"Date":d,"Utilization (%)":[48,51,53,50,56,58,55,61,63,59,65,66,68,68.4]})
        chart_line(df,"Date","Utilization (%)","ILL bandwidth utilization",80)
    with y:
        st.subheader("Live alerts")
        for level,msg in [("HIGH","Bandwidth forecast approaching 80%"),("MEDIUM","Firewall clients one below configured limit"),("LOW","Tata ILL invoice due in 10 days")]:
            st.markdown(f"<div class='np-card' style='margin-bottom:10px'><b>{level}</b><p>{html.escape(msg)}</p></div>",unsafe_allow_html=True)
    st.subheader("Recent incidents")
    st.dataframe(st.session_state.tickets,use_container_width=True,hide_index=True)

def network_monitoring():
    st.subheader("Network monitoring")
    st.caption("Sample WAN/ILL link data. Live SNMP polling is not connected.")
    df=pd.DataFrame([
        ["Chennai Office","Tata Communications","CHN-ILL-001","Online",24,.2,68.4],
        ["Bengaluru Office","ACT Fibernet","BLR-ILL-002","Online",31,.1,54.2],
        ["Chennai Branch","Hathway","CHN-ILL-003","Degraded",89,2.4,76.1],
        ["Coimbatore Office","Tata Communications","CBE-ILL-004","Online",28,.3,42.8]],
        columns=["Location","Provider","Circuit","Status","Latency (ms)","Packet loss (%)","Utilization (%)"])
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.info("Production next step: connect approved SNMP read-only polling or provider APIs.")

def bandwidth_forecasting():
    st.subheader("AI bandwidth forecasting")
    st.caption("Illustrative forecast only; this is not a trained Prophet/LSTM model.")
    link=st.selectbox("Circuit",["CHN-ILL-001 · Tata","BLR-ILL-002 · ACT","CHN-ILL-003 · Hathway"])
    threshold=st.slider("Alert threshold (%)",50,95,80)
    dates=pd.date_range(end=pd.Timestamp.today(),periods=30)
    hist=np.linspace(48,72,30)+np.sin(np.arange(30))*3
    future_dates=pd.date_range(start=dates[-1]+pd.Timedelta(days=1),periods=30)
    forecast=np.linspace(hist[-1],hist[-1]+13,30)
    fig=go.Figure()
    fig.add_trace(go.Scatter(x=dates,y=hist,name="Historical",mode="lines",line=dict(color=C["chart"],width=3)))
    fig.add_trace(go.Scatter(x=future_dates,y=forecast,name="Sample forecast",mode="lines",line=dict(color=C["green"],width=3,dash="dash")))
    fig.add_hline(y=threshold,line_dash="dot",line_color="#EF6464",annotation_text=f"{threshold}% alert")
    fig.update_layout(paper_bgcolor=C["panel"],plot_bgcolor=C["panel"],font_color=C["text"],margin=dict(l=10,r=10,t=30,b=10),xaxis_gridcolor=C["border"],yaxis_gridcolor=C["border"])
    st.plotly_chart(fig,use_container_width=True)
    hit=np.where(forecast>=threshold)[0]
    if len(hit): st.warning(f"Sample forecast crosses {threshold}% around {future_dates[hit[0]].date()}.")
    else: st.success(f"Sample forecast remains below {threshold}% for the next 30 days.")
    st.caption("Production: daily SNMP ingestion, model validation/retraining, scheduled jobs and Outlook/Teams alerts.")

def firewall_security():
    st.subheader("Firewall security & website access")
    st.caption("Simulated controls and events only. This page does not configure a real firewall.")
    a,b=st.columns(2)
    with a:
        st.markdown("### Client connection threshold")
        limit=st.number_input("Maximum configured clients",1,10000,int(st.session_state.firewall_limit))
        clients=st.number_input("Current connected clients (demo)",0,10000,int(st.session_state.firewall_clients))
        if st.button("Update threshold",type="primary"):
            st.session_state.firewall_limit=int(limit); st.session_state.firewall_clients=int(clients); st.rerun()
        if clients>=limit: st.error(f"Limit reached: {clients}/{limit}")
        elif clients>=limit-1: st.warning(f"One client below limit: {clients}/{limit}. Trigger notification.")
        else: st.success(f"Capacity available: {clients}/{limit}")
    with b:
        st.markdown("### Website policy simulator")
        domain=st.text_input("Website / domain","")
        action=st.selectbox("Action",["Block","Allow","Monitor"])
        category=st.selectbox("Category",["Social Media","Streaming","Uncategorized","Business Tools","Other"])
        if st.button("Add demo policy"):
            if domain.strip():
                row=pd.DataFrame([{"Time":datetime.now().strftime("%H:%M"),"User":"Policy Admin","Website":domain.strip(),"Action":action,"Policy":category}])
                st.session_state.firewall_events=pd.concat([st.session_state.firewall_events,row],ignore_index=True)
                st.success("Added to demo event list.")
            else: st.error("Enter a domain.")
    st.markdown("### Website access events")
    st.dataframe(st.session_state.firewall_events,use_container_width=True,hide_index=True)
    st.info("For real blocked-login detection, ingest firewall/web-filter logs with usernames, source IPs, domains, timestamps and policy decisions. Never collect passwords.")

def anomaly_detection():
    st.subheader("Network anomaly detection")
    st.caption("Illustrative latency samples. Replace with telemetry and a validated detection model.")
    rng=np.random.default_rng(12); times=pd.date_range(end=pd.Timestamp.now(),periods=48,freq="h")
    latency=rng.normal(35,5,48); latency[[12,31,39]]=[92,115,86]
    threshold=st.slider("Latency threshold (ms)",40,150,70)
    df=pd.DataFrame({"Time":times,"Latency (ms)":latency})
    df["Detection"]=np.where(df["Latency (ms)"]>threshold,"Anomaly","Normal")
    fig=px.scatter(df,x="Time",y="Latency (ms)",color="Detection",color_discrete_map={"Normal":C["green"],"Anomaly":"#EF6464"})
    fig.update_layout(paper_bgcolor=C["panel"],plot_bgcolor=C["panel"],font_color=C["text"],xaxis_gridcolor=C["border"],yaxis_gridcolor=C["border"])
    st.plotly_chart(fig,use_container_width=True)
    anomalies=df[df.Detection=="Anomaly"]
    st.metric("Detected anomaly samples",len(anomalies))
    if st.button("Create ticket for anomalies"):
        add_ticket(f"Investigate {len(anomalies)} latency anomaly samples","High","Network Team")
        st.success("Demo ticket created.")
    st.dataframe(anomalies,use_container_width=True,hide_index=True)

def ill_billing():
    st.subheader("ILL billing & invoice management")
    st.caption("Track monthly, quarterly and yearly ILL payments and invoice details.")
    df=st.session_state.invoices.copy()
    a,b,c=st.columns(3)
    with a: metric("Contracts",len(df),"Sample circuits")
    with b: metric("Total listed value",f"₹{df['Amount (₹)'].sum():,.0f}","Sample amounts")
    with c: metric("Due within 15 days",sum((pd.to_datetime(df["Next Due"])-pd.Timestamp.today().normalize()).dt.days<=15),"Review schedule")
    st.dataframe(df,use_container_width=True,hide_index=True)
    st.markdown("### Add invoice record")
    with st.form("invoice"):
        x,y=st.columns(2)
        with x:
            provider=st.text_input("Provider"); circuit=st.text_input("Circuit ID")
            cycle=st.selectbox("Billing cycle",["Monthly","Quarterly","Yearly"])
        with y:
            amount=st.number_input("Invoice amount (₹)",min_value=0,step=1000)
            paid=st.date_input("Last paid date",date.today())
            due=st.date_input("Next due date",date.today()+timedelta(days=30))
        file=st.file_uploader("Upload invoice",type=["pdf","jpg","jpeg","png"])
        save=st.form_submit_button("Save demo invoice",type="primary")
        if save:
            if not provider.strip() or not circuit.strip(): st.error("Provider and circuit ID are required.")
            else:
                row=pd.DataFrame([{"Provider":provider,"Circuit":circuit,"Cycle":cycle,"Amount (₹)":amount,"Last Paid":paid,"Next Due":due}])
                st.session_state.invoices=pd.concat([st.session_state.invoices,row],ignore_index=True)
                if file: st.info(f"{file.name} received for this session; persistent file storage is not configured.")
                st.success("Demo record saved."); st.rerun()
    st.caption("Production file retention requires secure object storage or an approved document repository.")

def log_intelligence():
    st.subheader("Log intelligence")
    st.caption("Rule-based demonstration. No commands are executed on network devices.")
    log=st.text_area("Paste a sanitized router/firewall log",height=150,
        value="2026-12-17 09:43:12 FW-EDGE DENY src=10.10.4.21 dst=unknown-login.example user=user07 reason=URL_CATEGORY_BLOCK")
    if st.button("Analyze log",type="primary"):
        t=log.lower()
        if "deny" in t or "blocked" in t:
            result="Blocked access / firewall policy event"
            advice="Review URL category, user/group policy, source IP and repeated attempts."
        elif "timeout" in t or "latency" in t:
            result="Connectivity / latency event"
            advice="Check WAN utilization, packet loss, interface errors, routes and provider status."
        elif "auth" in t or "login" in t or "failed" in t:
            result="Authentication event"
            advice="Review identity, timestamp, source IP and account status. Never request a user's password."
        else:
            result="Unclassified event"; advice="Correlate with device health and adjacent logs; escalate if impact persists."
        st.success("Classification: "+result); st.write("Suggested next steps:",advice)
        st.warning("Demo rule-based analysis, not an LLM diagnosis. Require human approval for production remediation.")

def microsoft_it():
    st.subheader("Microsoft 365 & IT support")
    st.caption("Sample administration workspace. No live tenant access is connected.")
    a,b,c=st.columns(3)
    with a: metric("M365 users","289","Illustrative count")
    with b: metric("Available licenses","11","Illustrative seats")
    with c: metric("Support requests","18","Sample monthly volume")
    items=[
        ("User administration","Joiner/mover/leaver, account status and license assignment."),
        ("License management","Business Basic, Business No Teams and Teams Essentials tracking."),
        ("Endpoint support","Laptop/desktop setup, asset allocation, troubleshooting and handover."),
        ("Outlook & Teams","Mailbox, calendar, Teams access and sign-in issue tracking."),
        ("Access review","Role review, MFA status and access approval workflow."),
        ("IT documentation","Asset register, network diagrams and support records."),
    ]
    cols=st.columns(3)
    for i,(title,desc) in enumerate(items):
        with cols[i%3]:
            st.markdown(f"<div class='np-card' style='min-height:125px;margin-bottom:12px'><b>{html.escape(title)}</b><p style='color:{C['muted']};font-size:13px'>{html.escape(desc)}</p></div>",unsafe_allow_html=True)
    st.info("Live Microsoft 365 data requires an approved Microsoft Graph / Entra ID integration and permissions.")

def tickets_reports():
    st.subheader("Tickets & reports")
    with st.form("new_ticket"):
        title=st.text_input("Issue title",placeholder="Example: ILL latency above threshold")
        x,y=st.columns(2)
        with x: priority=st.selectbox("Priority",["Low","Medium","High","Critical"])
        with y: owner=st.selectbox("Assignment",["IT Support","Network Team","Security Team"])
        create=st.form_submit_button("Create incident",type="primary")
        if create:
            if title.strip():
                add_ticket(title,priority,owner); st.success("Demo ticket created."); st.rerun()
            else: st.error("Enter an issue title.")
    st.dataframe(st.session_state.tickets,use_container_width=True,hide_index=True)
    st.download_button("Download incident register (CSV)",st.session_state.tickets.to_csv(index=False).encode(),
                       "netpulse_incidents.csv","text/csv")


def broadband_ill_circuits():
    st.subheader("Broadband & ILL circuit register")
    st.caption("Maintain provider, circuit, plan, speed, location and SLA details for every WAN connection.")
    df = st.session_state.circuits.copy()
    total = len(df)
    healthy = int((df["Status"] == "Healthy").sum())
    weak = int((df["Status"] == "Weak").sum())
    down = int((df["Status"] == "Down").sum())
    a,b,c,d = st.columns(4)
    with a: metric("Total circuits", total, "Broadband + dedicated ILL")
    with b: metric("Healthy", healthy, "Operating normally")
    with c: metric("Weak", weak, "Needs investigation")
    with d: metric("Down", down, "Requires immediate action")
    st.markdown("### Circuit inventory")
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.markdown("### Add / update circuit")
    with st.form("circuit_form"):
        x,y,z = st.columns(3)
        with x:
            cid = st.text_input("Circuit ID", placeholder="CHN-BB-003")
            location = st.text_input("Office / location", placeholder="Chennai Office")
            connection = st.selectbox("Connection type", ["Broadband", "ILL", "Leased Line", "4G/5G Backup"])
        with y:
            provider = st.text_input("ISP / provider", placeholder="Provider name")
            plan = st.text_input("Plan / committed speed", placeholder="300 Mbps / 100 Mbps Dedicated")
            wan_ip = st.text_input("WAN IP (optional)", placeholder="Public or private WAN IP")
        with z:
            dl = st.number_input("Latest download speed (Mbps)", min_value=0.0, max_value=100000.0, value=0.0)
            ul = st.number_input("Latest upload speed (Mbps)", min_value=0.0, max_value=100000.0, value=0.0)
            sla = st.number_input("SLA target (%)", min_value=0.0, max_value=100.0, value=99.5)
        save = st.form_submit_button("Save circuit details", type="primary")
        if save:
            if not cid.strip() or not location.strip() or not provider.strip():
                st.error("Circuit ID, location and provider are required.")
            else:
                status = "Down" if dl == 0 and ul == 0 else "Healthy"
                row = pd.DataFrame([{"Circuit ID":cid.strip(),"Location":location.strip(),"Connection":connection,
                    "Provider":provider.strip(),"Plan":plan.strip(),"Download (Mbps)":dl,"Upload (Mbps)":ul,
                    "Status":status,"WAN IP":wan_ip.strip(),"SLA (%)":sla}])
                old = st.session_state.circuits
                old = old[old["Circuit ID"] != cid.strip()]
                st.session_state.circuits = pd.concat([old,row],ignore_index=True)
                st.success("Circuit record saved in this app session.")
                st.rerun()
    st.info("For live readings, deploy a monitoring agent at each site or poll router/firewall interfaces through approved SNMP/API access. Browser-only Streamlit cannot continuously measure every office link by itself.")


def diagnosis_for_measurement(status, latency, loss, download, upload):
    """Transparent rule-based guidance for demo; replace/enrich with an approved AI service."""
    if status == "Down" or (download == 0 and upload == 0):
        return ("Possible WAN outage, power issue, fibre/ONT fault, router interface down, or ISP-side outage.",
                "1. Check router/ONT power and link LEDs. 2. Verify WAN interface and gateway reachability. "
                "3. Check upstream ISP outage notice. 4. Raise ISP ticket with exact outage start time, circuit ID and test evidence. "
                "5. Confirm recovery with repeated ping and speed tests.")
    if loss >= 5 or latency >= 150:
        return ("Severe packet loss / high latency. Possible congestion, poor Wi-Fi, damaged cable/fibre, duplex/interface errors, or ISP routing issue.",
                "1. Compare wired test against Wi-Fi test. 2. Check router CPU, WAN utilisation and interface errors. "
                "3. Run ping/traceroute to gateway and external targets. 4. Check ISP line quality and request provider investigation.")
    if loss >= 2 or latency >= 80 or download < 0.5 * max(1, download + 1):
        return ("Degraded link quality. Congestion, weak Wi-Fi signal, overloaded access point, interference or ISP impairment may be responsible.",
                "1. Test directly from a wired laptop. 2. Compare measured speed with subscribed plan. "
                "3. Review AP/client load and channel interference. 4. Check WAN utilisation and packet loss. 5. Escalate to ISP if wired tests remain poor.")
    if latency >= 50 or loss > 0.5:
        return ("Early warning: latency or packet loss is above the preferred operating range.",
                "1. Capture another sample after 2-5 minutes. 2. Check bandwidth utilisation and Wi-Fi signal. "
                "3. Review recent network changes and monitor trend before escalation.")
    return ("No obvious fault in this sample. Continue monitoring and compare against the circuit's committed speed and baseline.",
            "1. Repeat speed and latency tests at peak and off-peak times. 2. Retain samples for trend analysis. 3. Confirm user experience with the site contact.")


def network_health_downtime():
    st.subheader("Network health, weak-link alerts & downtime")
    st.caption("Every captured measurement/event is timestamped to the second. Sample values are not live telemetry.")
    events = st.session_state.network_events.copy()
    down_count = int((events["Event"] == "Down").sum())
    weak_count = int((events["Event"] == "Weak").sum())
    open_count = int((events["Status"] == "Open").sum())
    a,b,c,d = st.columns(4)
    with a: metric("Recorded events", len(events), "Event history")
    with b: metric("Weak-link events", weak_count, "Degraded performance")
    with c: metric("Down events", down_count, "Outage records")
    with d: metric("Open incidents", open_count, "Awaiting resolution")
    st.markdown("### Record a network measurement")
    st.caption("Use a test result from a site monitoring agent, router, firewall or wired speed test.")
    circuit_options = st.session_state.circuits["Circuit ID"].tolist()
    with st.form("measurement_form"):
        c1,c2,c3 = st.columns(3)
        with c1:
            circuit_id = st.selectbox("Circuit", circuit_options)
            measured_status = st.selectbox("Observed state", ["Healthy","Weak","Down","Recovered"])
            latency = st.number_input("Latency (ms)", min_value=0.0, max_value=60000.0, value=25.0)
        with c2:
            packet_loss = st.number_input("Packet loss (%)", min_value=0.0, max_value=100.0, value=0.0)
            download = st.number_input("Download speed (Mbps)", min_value=0.0, max_value=100000.0, value=100.0)
            upload = st.number_input("Upload speed (Mbps)", min_value=0.0, max_value=100000.0, value=100.0)
        with c3:
            duration = st.number_input("Incident duration (seconds, if known)", min_value=0, max_value=31536000, value=0)
            isp_ticket = st.text_input("ISP ticket / reference (optional)")
            technician = st.text_input("Checked by", placeholder="IT Support / Network Team")
        submitted = st.form_submit_button("Save measurement & generate diagnosis", type="primary")
        if submitted:
            now = datetime.now().astimezone().isoformat(timespec="seconds")
            circuit_row = st.session_state.circuits[st.session_state.circuits["Circuit ID"] == circuit_id].iloc[0]
            inferred = measured_status
            if measured_status == "Healthy" and (latency >= 150 or packet_loss >= 5):
                inferred = "Weak"
            if measured_status != "Down" and download == 0 and upload == 0:
                inferred = "Down"
            root_cause, resolution = diagnosis_for_measurement(inferred, latency, packet_loss, download, upload)
            event_id = f"NET-{datetime.now().strftime('%Y%m%d-%H%M%S')}-{len(st.session_state.network_events)+1:03d}"
            event = pd.DataFrame([{
                "Event ID":event_id, "Timestamp":now, "Circuit ID":circuit_id,
                "Location":circuit_row["Location"], "Event":inferred, "Latency (ms)":latency,
                "Packet Loss (%)":packet_loss, "Download (Mbps)":download, "Upload (Mbps)":upload,
                "Duration (seconds)":int(duration), "ISP Ticket":isp_ticket.strip(),
                "Checked By":technician.strip(), "Root Cause":root_cause,
                "Resolution":resolution, "Status":"Open" if inferred in ["Weak","Down"] else "Monitoring"
            }])
            st.session_state.network_events = pd.concat([st.session_state.network_events,event],ignore_index=True)
            st.session_state.last_diagnosis = (inferred, root_cause, resolution, now, event_id)
            st.success(f"Measurement saved at {now}")
    if "last_diagnosis" in st.session_state:
        state, cause, advice, ts, eid = st.session_state.last_diagnosis
        st.markdown("### AI-assisted troubleshooting guidance")
        st.info(f"Latest event: {state} · {eid} · {ts}")
        st.write("**Possible cause:**", cause)
        st.write("**Recommended troubleshooting:**", advice)
        st.caption("This is transparent rule-based guidance in the current demo, not an autonomous AI diagnosis. Validate findings before making network changes.")
    st.markdown("### Event history with exact timestamps")
    if not events.empty:
        events["Timestamp"] = events["Timestamp"].astype(str)
        f1,f2,f3 = st.columns(3)
        with f1:
            circuit_filter = st.selectbox("Filter circuit", ["All"] + sorted(events["Circuit ID"].dropna().unique().tolist()), key="event_circuit_filter")
        with f2:
            type_filter = st.selectbox("Filter event", ["All"] + sorted(events["Event"].dropna().unique().tolist()), key="event_type_filter")
        with f3:
            status_filter = st.selectbox("Filter incident status", ["All"] + sorted(events["Status"].dropna().unique().tolist()), key="event_status_filter")
        filtered = events.copy()
        if circuit_filter != "All": filtered = filtered[filtered["Circuit ID"] == circuit_filter]
        if type_filter != "All": filtered = filtered[filtered["Event"] == type_filter]
        if status_filter != "All": filtered = filtered[filtered["Status"] == status_filter]
        st.dataframe(filtered.sort_values("Timestamp",ascending=False),use_container_width=True,hide_index=True)
        st.download_button("Download filtered event history (CSV)",filtered.to_csv(index=False).encode("utf-8"),
                           "netpulse_network_events.csv","text/csv")
        st.download_button("Download complete event history (CSV)",events.to_csv(index=False).encode("utf-8"),
                           "netpulse_all_network_events.csv","text/csv",key="all_events_download")
    else:
        st.info("No network events have been recorded yet.")
    st.markdown("### Update incident resolution")
    if not events.empty:
        ids = events["Event ID"].astype(str).tolist()
        selected_event = st.selectbox("Select event to update",ids)
        resolution_note = st.text_area("Work performed / resolution notes",placeholder="Example: ISP reset ONT; link stable after repeated tests.")
        new_status = st.selectbox("Incident status",["Open","In Progress","Resolved","Closed"])
        if st.button("Update incident status"):
            idx = st.session_state.network_events.index[st.session_state.network_events["Event ID"].astype(str)==selected_event]
            if len(idx):
                st.session_state.network_events.loc[idx,"Status"] = new_status
                if resolution_note.strip():
                    old_note = str(st.session_state.network_events.loc[idx[0],"Resolution"])
                    st.session_state.network_events.loc[idx,"Resolution"] = old_note + " | " + resolution_note.strip()
                st.success("Incident updated.")
                st.rerun()


def data_export():
    st.subheader("Data centre & report exports")
    st.caption("Download network measurements, circuit inventory, outage history, incidents and billing data for monthly reviews.")
    exports = [
        ("Network event / downtime history", st.session_state.network_events, "netpulse_network_events.csv"),
        ("Broadband & ILL circuit register", st.session_state.circuits, "netpulse_circuit_inventory.csv"),
        ("ILL invoices & billing register", st.session_state.invoices, "netpulse_ill_invoices.csv"),
        ("IT incident register", st.session_state.tickets, "netpulse_incidents.csv"),
        ("Firewall / website access events", st.session_state.firewall_events, "netpulse_firewall_events.csv"),
    ]
    for title, frame, filename in exports:
        with st.container(border=True):
            x,y = st.columns([4,1])
            with x:
                st.markdown(f"**{title}**")
                st.caption(f"{len(frame)} records · CSV format · Opens in Excel")
            with y:
                st.download_button("Download CSV",frame.to_csv(index=False).encode("utf-8"),filename,"text/csv",key=f"export_{filename}")
    st.markdown("### Export selected date range")
    st.caption("Date-range export applies to network event history. Timestamp values retain seconds and timezone offset.")
    if not st.session_state.network_events.empty:
        parsed = pd.to_datetime(st.session_state.network_events["Timestamp"],errors="coerce",utc=True)
        min_date = parsed.min().date()
        max_date = parsed.max().date()
        start_date,end_date = st.date_input("Event date range",value=(min_date,max_date),key="export_date_range")
        dated = st.session_state.network_events.copy()
        dated["_parsed"] = parsed
        if start_date and end_date:
            dated = dated[(dated["_parsed"].dt.date >= start_date) & (dated["_parsed"].dt.date <= end_date)]
        dated = dated.drop(columns=["_parsed"])
        st.write(f"Matching records: **{len(dated)}**")
        st.download_button("Download selected date range",dated.to_csv(index=False).encode("utf-8"),
                           "netpulse_selected_date_range.csv","text/csv",key="range_export")
    st.warning("Current demo stores records in Streamlit session state. For durable history across restarts and users, connect a central database (PostgreSQL/Azure SQL) and object storage, with access controls and backups.")


# ------------------------------- App -------------------------------
if not st.session_state.authenticated:
    login()
else:
    with st.sidebar:
        st.markdown("<div class='np-brand' style='font-size:19px'><span class='np-shield' style='width:38px;height:38px'>♢</span>NETPULSE AI</div><div class='np-kicker' style='letter-spacing:2px'>NETWORK OPERATIONS CENTER</div>",unsafe_allow_html=True)
        st.write("")
        st.caption(st.session_state.user_email)
        st.caption("Role: "+st.session_state.user_role)
        st.divider()
        st.session_state.page=st.radio("NAVIGATION",PAGES,index=PAGES.index(st.session_state.page))
        new_theme=st.radio("APPEARANCE",["Dark","Light"],horizontal=True,index=0 if st.session_state.theme=="Dark" else 1)
        if new_theme!=st.session_state.theme:
            st.session_state.theme=new_theme; st.rerun()
        st.caption("Demo data · Integrations not connected")
        if st.button("Sign out",use_container_width=True):
            st.session_state.authenticated=False; st.session_state.user_email=""; st.session_state.user_role=""; st.rerun()
    h1,h2=st.columns([5,1])
    with h1:
        st.title("NETPULSE AI"); st.caption("Network Intelligence & Security Center")
    with h2:
        st.markdown("<div style='padding-top:18px;text-align:right'><span class='np-pill'>● DEMO ONLINE</span></div>",unsafe_allow_html=True)
    st.divider()
    page=st.session_state.page
    if page=="Overview": overview()
    elif page=="Network Monitoring": network_monitoring()
    elif page=="Broadband & ILL Circuits": broadband_ill_circuits()
    elif page=="Network Health & Downtime": network_health_downtime()
    elif page=="Data Export": data_export()
    elif page=="Bandwidth Forecasting": bandwidth_forecasting()
    elif page=="Firewall Security": firewall_security()
    elif page=="Anomaly Detection": anomaly_detection()
    elif page=="ILL Billing & Invoices": ill_billing()
    elif page=="Log Intelligence": log_intelligence()
    elif page=="Microsoft 365 & IT Support": microsoft_it()
    elif page=="Tickets & Reports": tickets_reports()
    st.divider()
    st.caption("NETPULSE AI · Demonstration build · Sample data only · Connect approved integrations before production use.")
