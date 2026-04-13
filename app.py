import streamlit as st
from model import predict_news, fact_check

st.title("📰 Fake News Detection System")

news = st.text_area("Enter News Text:")

if st.button("Check", key="check_button"):
    result = predict_news(news)
    fact = fact_check(news)

    st.write("### 🧠 AI Prediction:")
    if result == "FAKE":
        st.error("❌ This is Fake News")
    else:
        st.success("✅ This is Real News")

    st.write("### 🌐 Fact Check (Wikipedia):")
    st.info(fact)