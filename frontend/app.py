import streamlit as st


st.set_page_config(page_title="Novel Lounge", layout="wide")
st.title("Novel Lounge")
st.write("Welcome to Novel Lounge! This is where book reviews spark conversations")

with st.sidebar:
    st.image("logo.png", width = 180)