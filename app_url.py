import re
import joblib
import pandas as pd
import streamlit as st
from urllib.parse import urlparse

bundle = joblib.load("url_model.pkl")
model, columns = bundle["model"], bundle["columns"]

WORDS = ["login", "verify", "secure", "account", "update", "bank", "confirm", "signin", "paypal", "password"]

def extract_features(url):
    url = str(url).strip()
    full = url if url.startswith(("http://", "https://")) else "http://" + url
    p = urlparse(full)
    host, path = p.netloc.lower(), p.path
    return {
        "url_length": len(url),
        "host_length": len(host),
        "path_length": len(path),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "num_digits": sum(c.isdigit() for c in url),
        "digit_ratio": sum(c.isdigit() for c in url) / max(len(url), 1),
        "num_special": len(re.findall(r"[@?=&%_~#]", url)),
        "num_slashes": url.count("/"),
        "path_depth": path.count("/"),
        "num_params": url.count("="),
        "has_at": int("@" in url),
        "has_ip": int(bool(re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}(:\d+)?", host))),
        "has_port": int(bool(re.search(r":\d+$", host))),
        "uses_https": int(p.scheme == "https"),
        "num_subdomains": max(host.count(".") - 1, 0),
        "has_suspicious_word": int(any(w in url.lower() for w in WORDS)),
    }

st.title("Phishing / Malicious URL Detector")
st.write("Paste a URL and the model will check it. It never opens the website.")

url = st.text_input("Enter a URL", placeholder="http://secure-login.paypal-verify.com/update?id=123")

if st.button("Check URL") and url.strip():
    feats = pd.DataFrame([extract_features(url)])[columns]
    p_bad = model.predict_proba(feats)[0][1]
    if p_bad >= 0.5:
        st.error(f"Malicious / Phishing ({p_bad:.0%} confidence)")
    else:
        st.success(f"Looks Benign ({1 - p_bad:.0%} confidence)")
    with st.expander("Features the model saw"):
        st.dataframe(feats.T.rename(columns={0: "value"}))
