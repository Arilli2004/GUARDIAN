import streamlit as st

st.set_page_config(page_title="GUARDIAN", layout="wide", page_icon="🛡️")

from ui.theme import apply_theme
from ui.state import init_state
from ui.navigation import sidebar_nav

import ui.pages.command_center as command_center
import ui.pages.customer_simulator as customer_simulator
import ui.pages.live_transactions as live_transactions
import ui.pages.investigation as investigation
import ui.pages.delivery as delivery
import ui.pages.radar as radar
import ui.pages.returns as returns
import ui.pages.chargebacks as chargebacks
import ui.pages.evidence as evidence
import ui.pages.metrics as metrics
import ui.pages.policies as policies
import ui.pages.demo as demo

apply_theme()
init_state()
sidebar_nav()

page = st.session_state.active_page

if page == "🏠 Command Center": command_center.render()
elif page == "🛒 Customer Simulator": customer_simulator.render()
elif page == "⚡ Live Transactions": live_transactions.render()
elif page == "🔍 Order Investigation": investigation.render()
elif page == "📦 Delivery": delivery.render()
elif page == "🕸️ Guardian Radar": radar.render()
elif page == "↩️ Returns": returns.render()
elif page == "🛡️ Chargebacks": chargebacks.render()
elif page == "📄 Evidence Center": evidence.render()
elif page == "📊 Model Performance": metrics.render()
elif page == "⚙️ Policies": policies.render()
elif page == "🎬 Demo Mode": demo.render()
else: command_center.render()
