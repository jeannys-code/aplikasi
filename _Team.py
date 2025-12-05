import streamlit as st

st.title("Team Members")

col1, col2, col3 = st.columns(3)

with col1:
    st.image("assets/jeanny.jpg", use_column_width=True)
    st.subheader("Jeanny Sherenita")
    st.text("Developer")

with col2:
    st.image("assets/lasmaida.jpg", use_column_width=True)
    st.subheader("Lasmaida")
    st.text("Researcher")

with col3:
    st.image("assets/mutia.jpg", use_column_width=True)
    st.subheader("Mutia")
    st.text("Designer")
