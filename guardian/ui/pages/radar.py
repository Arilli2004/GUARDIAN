import streamlit as st
import pandas as pd
import os

def render():
    st.title("Guardian Radar")
    st.markdown("Network analysis and abuse rings visualization.")
    
    csv_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'raw', 'abuse_rings.csv'))
    
    if os.path.exists(csv_path):
        df_rings = pd.read_csv(csv_path)
        ring = df_rings.iloc[0] # Take the top ring (RING-001) for the demo
        
        c1, c2 = st.columns([3, 1])
        with c1:
            st.markdown(f"### {ring['ring_type']} Cluster: {ring['ring_id']}")
            st.markdown("**(Graph rendering powered by NetworkX disabled for performance)**")
            st.markdown(f"""
            ```text
                             [ SHARED NODE ]
                            /       |       \
                           /        |        \
                     C-SUSP      C-1941     C-3021
                          \         |        /
                           \        |       /
                             [ SUSPICIOUS ]
            ```
            """)
        with c2:
            st.subheader("Network Risk")
            if ring['risk_level'] == 'CRITICAL':
                st.error("CRITICAL")
            else:
                st.warning(ring['risk_level'])
                
            st.markdown(f"""
            - **Ring Type:** {ring['ring_type']}
            - **Estimated Exposure:** ₹{ring['estimated_exposure']}
            """)
    else:
        st.warning("Radar data not found. Please run the AI pipeline.")
