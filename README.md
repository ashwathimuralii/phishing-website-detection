# Phishing Website Detection

Machine learning project that detects phishing and malicious websites, with a Streamlit demo app.

## Versions
- **Version 1:** 30 pre-extracted features (Kaggle "Phishing website dataset"). Best model: XGBoost, 95.2% accuracy, 95.7% recall on phishing.
- **Version 2:** Paste a URL; features are extracted from the URL text. Dataset: Kaggle "Malicious And Benign URLs", balanced sample of 40,000 URLs.

## Models compared
Logistic Regression, Decision Tree, Random Forest, XGBoost

## Files
- `phishing_detection.ipynb`: Version 1 notebook
- `phishing_urls.ipynb`: Version 2 notebook
- `app.py`: Version 1 demo app
- `app_url.py`: Version 2 demo app (paste a URL)
- `phishing_model.pkl`, `url_model.pkl`: saved trained models

## Datasets (not included in this repo)
- Kaggle: "Phishing website dataset" (Akash Kumar)
- Kaggle: "Malicious And Benign URLs" (Siddharth Kumar)

## Run it
```
pip install -r requirements.txt
streamlit run app_url.py
```

## Limitations
- Version 2 only reads the URL text and never visits the website.
- Datasets are older, so newer phishing tricks may be missed.
- "Malicious" in the URL dataset includes phishing, malware and defacement URLs.
- Version 1 takes pre-extracted feature values, not a raw URL.

## Tech
Python, pandas, scikit-learn, XGBoost, Streamlit
