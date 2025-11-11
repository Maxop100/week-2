import streamlit as st
import joblib
st.set_page_config(page_title="EV Price Predictor + Chat", layout="centered")
st.title("EV Price Predictor + Simple Chatbot")
data = joblib.load("model/ev_price_model.joblib")
model = data["model"]
features = data["features"]
st.markdown("Use the form below to input EV features and get a price prediction (in thousands INR).")
with st.form("predict_form"):
    inputs = {}
    for f in features:
        if f in ['year','seating']:
            val = st.number_input(f, value=2023 if f=='year' else 5, step=1)
        else:
            val = st.number_input(f, value=0.0)
        inputs[f] = val
    submitted = st.form_submit_button("Predict price")
    if submitted:
        X = [inputs[f] for f in features]
        pred = model.predict([X])[0]
        st.success(f"Predicted price: {round(pred,2)} thousands INR")
st.markdown('---')
st.subheader("Chat with the predictor")
chat_input = st.text_input("Enter a message (e.g. 'predict price' or 'hello')")
if st.button("Send"):
    msg = chat_input.lower()
    if any(k in msg for k in ['price','predict','cost']):
        st.info("To use prediction via chat, fill the form above and press Predict. The Streamlit chat is a simple demo.")
    elif 'hello' in msg or 'hi' in msg:
        st.write("Hi! I'm a tiny EV assistant. Use the form above to predict prices.")
    else:
        st.write("I can predict EV prices if you provide features. Try entering 'predict' or use the form.")
