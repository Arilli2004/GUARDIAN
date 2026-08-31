import streamlit as st

def render():
    st.title("Guardian Radar")
    st.markdown("Network analysis and abuse rings visualization.")
    
    c1, c2 = st.columns([3, 1])
    with c1:
        st.markdown("*Graph visualization placeholder*")
        st.markdown("""
        ```text
                         DEV-27
                        /  |  \
                       /   |   \
                     C1    C2    C3
                      \    |    /
                       \   |   /
                        ADDR-09
        ```
        """)
    with c2:
        st.subheader("Network Risk")
        st.error("91%")
        st.markdown("""
        - **Connected Accounts:** 7
        - **Shared Devices:** 2
        - **Shared Addresses:** 3
        - **Returns:** 11
        - **Potential Exposure:** ₹98,400
        """)
