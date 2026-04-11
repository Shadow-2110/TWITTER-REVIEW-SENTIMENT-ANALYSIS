import streamlit as st
import pickle
import re

# -------- KEEP APP AWAKE --------
import threading
import time
import requests

APP_URL = "https://twitter-review-sentiment-analysis-y9dcxfrxzd74cmacxgx82m.streamlit.app/"

def keep_alive():
    while True:
        try:
            requests.get(APP_URL, timeout=10)
            print("App pinged")
        except Exception as e:
            print("Ping failed:", e)
        time.sleep(600)  # every 10 minutes

threading.Thread(target=keep_alive, daemon=True).start()
# --------------------------------


# page config
st.set_page_config(page_title="Twitter Sentiment Analysis", page_icon="🐦")

# load model & vectorizer
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# text cleaning function
def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    return text

# UI
st.title("🐦 Twitter Review Sentiment Analysis About Borderland 4 Game")
st.write("Enter a tweet and predict its sentiment")

user_input = st.text_area("Enter Tweet:")

if st.button("Predict Sentiment"):
    if user_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        cleaned = clean_text(user_input)
        vect_text = vectorizer.transform([cleaned])
        prediction = model.predict(vect_text)[0]

        if prediction == 1:
            st.success("😊 Positive Sentiment")
        elif prediction == 0:
            st.error("😡 Negative Sentiment")
        else:
            st.info("😐 Neutral Sentiment")
