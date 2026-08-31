import streamlit as st
import datetime

def format_currency(val):
    return f"₹{val:,.0f}"

def kpi_card(title, value, color_class=""):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">{title}</div>
        <div class="kpi-value {color_class}">{value}</div>
    </div>
    """, unsafe_allow_html=True)

def badge(text, level="info"):
    st.markdown(f'<span class="badge badge-{level}">{text}</span>', unsafe_allow_html=True)

def add_event(msg):
    now = datetime.datetime.now().strftime("%H:%M:%S")
    st.session_state.live_events.insert(0, {"time": now, "msg": msg})

def render_feed():
    st.subheader("Guardian Live Feed")
    for ev in st.session_state.live_events[:15]:
        st.markdown(f'<div class="feed-event"><span class="feed-time">{ev["time"]}</span>{ev["msg"]}</div>', unsafe_allow_html=True)
