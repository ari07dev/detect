import streamlit as st
import pandas as pd


st.title('Industrial MTM Analytics Dashboard')


uploaded_file = st.file_uploader(
    'Upload MTM Excel Report',
    type=['xlsx']
)


if uploaded_file:

    df = pd.read_excel(uploaded_file)

    st.dataframe(df)

    st.subheader('Action Distribution')

    action_counts = df['action'].value_counts()

    st.bar_chart(action_counts)