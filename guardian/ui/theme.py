import streamlit as st

def apply_theme():
    st.markdown("""
    <style>
    .stApp {
        background-color: #121212;
        color: #E0E0E0;
    }
    /* Main elements */
    h1, h2, h3, h4 {
        color: #FFFFFF !important;
        font-family: 'Inter', sans-serif;
    }
    /* KPI Cards */
    .kpi-card {
        background-color: #1E1E1E;
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #333;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    .kpi-title {
        font-size: 13px;
        color: #A0A0A0;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 32px;
        font-weight: 700;
        color: #FFFFFF;
    }
    /* Colors */
    .color-low { color: #10B981 !important; }
    .color-medium { color: #F59E0B !important; }
    .color-high { color: #F97316 !important; }
    .color-critical { color: #EF4444 !important; }
    .color-info { color: #3B82F6 !important; }
    
    /* Badges */
    .badge {
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 600;
        display: inline-block;
    }
    .badge-low { background: rgba(16, 185, 129, 0.15); color: #10B981; border: 1px solid rgba(16, 185, 129, 0.3); }
    .badge-medium { background: rgba(245, 158, 11, 0.15); color: #F59E0B; border: 1px solid rgba(245, 158, 11, 0.3); }
    .badge-high { background: rgba(249, 115, 22, 0.15); color: #F97316; border: 1px solid rgba(249, 115, 22, 0.3); }
    .badge-critical { background: rgba(239, 68, 68, 0.15); color: #EF4444; border: 1px solid rgba(239, 68, 68, 0.3); }
    .badge-info { background: rgba(59, 130, 246, 0.15); color: #3B82F6; border: 1px solid rgba(59, 130, 246, 0.3); }
    
    /* Live Feed */
    .feed-event {
        padding: 8px 0;
        border-bottom: 1px solid #2A2A2A;
        font-size: 14px;
    }
    .feed-time {
        color: #888;
        font-family: monospace;
        margin-right: 10px;
    }
    
    /* Tables */
    .stTable {
        background-color: #1E1E1E;
        border-radius: 8px;
    }
    th {
        background-color: #252525 !important;
        color: #A0A0A0 !important;
    }
    td {
        color: #E0E0E0 !important;
    }
    </style>
    """, unsafe_allow_html=True)
