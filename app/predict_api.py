
from flask import Flask, request, jsonify
import joblib
import numpy as np
app = Flask(__name__)
data = joblib.load("../model/ev_price_model.joblib")
model = data["model"]
features_order = data["features"]
def predict_from_json(feat_json):
    x = []
    for f in features_order:
        if f not in feat_json:
            raise ValueError(f"Missing feature: {f}")
        x.append(float(feat_json[f]))
    x = np.array(x).reshape(1,-1)
    pred = model.predict(x)[0]
    return round(float(pred),2)
@app.route("/predict", methods=["POST"])
def predict():
    payload = request.get_json(force=True)
    try:
        pred = predict_from_json(payload)
        return jsonify({"predicted_price_thousands": pred, "unit":"thousands INR"})
    except Exception as e:
        return jsonify({"error": str(e)}), 400
@app.route("/chat", methods=["POST"])
def chat():
    payload = request.get_json(force=True)
    msg = payload.get("message", "").lower()
    if any(k in msg for k in ["price", "predict", "cost"]):
        feat = payload.get("features")
        if feat:
            try:
                pred = predict_from_json(feat)
                return jsonify({"reply": f"I predict the EV's price ≈ {pred} thousands INR."})
            except Exception as e:
                return jsonify({"reply": f"Couldn't predict because: {str(e)}"}), 400
        else:
            return jsonify({"reply": "To predict price, POST to /predict with JSON features: ['year', 'battery_kwh', 'efficiency_wh_per_km', 'range_km', 'horsepower', 'curb_weight_kg', 'seating', 'brand_popularity', 'fast_charge_kw', 'charging_time_hr']"})
    if "hello" in msg or "hi" in msg:
        return jsonify({"reply":"Hello! Ask me to predict an EV price by saying 'predict' and include features."})
    if "thanks" in msg or "thank" in msg:
        return jsonify({"reply":"You're welcome! Anything else about EVs I can help with?"})
    return jsonify({"reply":"I can predict EV prices. Say 'predict' and provide features, or call /predict endpoint."})
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860, debug=True)
