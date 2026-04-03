import streamlit as st
import pickle
from src.preprocess import clean_text

# Load model
model = pickle.load(open("models/model.pkl", "rb"))
vectorizer = pickle.load(open("models/vectorizer.pkl", "rb"))

st.title("Fake News Detection App")

# Input
news = st.text_area("Enter News Article")

if st.button("Check News"):

    cleaned = clean_text(news)

    vec = vectorizer.transform([cleaned])

    prediction = model.predict(vec)

    if prediction[0] == 1:
        st.success("Real News ✅")
    else:
        st.error("Fake News ❌")