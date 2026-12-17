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

