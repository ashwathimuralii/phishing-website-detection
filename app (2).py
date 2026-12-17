import streamlit as st
import joblib
import pandas as pd

bundle = joblib.load("phishing_model.pkl")
model = bundle["model"]

st.title("Phishing Website Detector")
st.write("Pick the website's characteristics. In general: -1 = phishing sign, 0 = suspicious, 1 = legitimate sign.")

values = dict(bundle["defaults"])
for col in bundle["top"]:
    opts = bundle["options"][col]
    values[col] = st.selectbox(col, opts, index=opts.index(values[col]))

if st.button("Check website"):
    row = pd.DataFrame([values])[bundle["columns"]]
    p_legit = model.predict_proba(row)[0][1]
    if p_legit >= 0.5:
        st.success(f"Legitimate ({p_legit:.0%} confidence)")
    else:
        st.error(f"Phishing ({1 - p_legit:.0%} confidence)")
