import streamlit as st
import joblib

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Sentiment Analysis App",
    page_icon="💬",
    layout="centered"
)

st.title("💬 Customer Review Sentiment Analysis")
st.write("Enter a product review to predict sentiment")

# ---------------- LOAD MODEL ----------------
@st.cache_resource
def load_model():
    return joblib.load("sentiment_model.pkl")

model = load_model()

# ---------------- USER INPUT ----------------
review_text = st.text_area(
    "📝 Enter Review Text",
    height=150,
    placeholder="Example: This product is amazing and worth the money!"
)

# ---------------- PREDICTION ----------------
if st.button("🔍 Predict Sentiment"):
    if review_text.strip() == "":
        st.warning("⚠️ Please enter a review text")
    else:
        prediction = model.predict([review_text])[0]

        if prediction == 1:
            st.success("😊 Sentiment: POSITIVE")
        else:
            st.error("😠 Sentiment: NEGATIVE")
