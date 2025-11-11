# EV Price Predictor (Flask + Streamlit)

This repository contains a demo EV price prediction project with:
- a pretrained Random Forest model (`model/ev_price_model.joblib`)
- a small Flask API (`app/predict_api.py`) that serves predictions and a simple chatbot endpoint
- a Streamlit frontend (`app/ev_chat_streamlit.py`) that lets users input features and chat with the demo assistant
- a synthetic dataset (`data/ev_data.csv`) used to train the model
- feature importance image (`app/feature_importances.png`)

## Quick start

1. Clone the repo:
```bash
git clone <your-repo-url>
cd EV_Price_Predictor
```

2. (Optional) Create and activate a virtual environment.

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the Flask API:
```bash
python app/predict_api.py
```

5. Run Streamlit in another terminal:
```bash
streamlit run app/ev_chat_streamlit.py
```
