import streamlit as st
import pickle

# Load saved files
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
model = pickle.load(open("model.pkl", "rb"))

st.title("📧 Email Spam Classifier")

user_input = st.text_area("Enter the email text:")

if st.button("Predict"):
    transformed = vectorizer.transform([user_input])
    prediction = model.predict(transformed)[0]
    if prediction == 1:
        st.error("🚨 This is SPAM!")
    else:
        st.success("✅ This is NOT Spam.")
