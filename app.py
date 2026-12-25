from flask import Flask, jsonify, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("fraud_model.pkl")

# Ustunlar model o'qitilgandagi nomlar va tartibda bo'lishi shart
FEATURES = list(model.feature_names_in_)


def scaled(name, value):
    """scaled_amount / scaled_time ni modeldagi StandardScaler statistikasidan hisoblaydi.

    Ular Amount / Time ning chiziqli nusxasi: scaled = (x - markaz) / kenglik.
    """
    scaler = model[0]
    raw = FEATURES.index(name)
    copy = FEATURES.index("scaled_" + name.lower())
    width = scaler.scale_[raw] / scaler.scale_[copy]
    center = scaler.mean_[raw] - scaler.mean_[copy] * width
    return (value - center) / width

# API = application programming interface

# Flask = framework /

@app.route("/")
def home():
    return jsonify({
        "message": "FraudGuard AI API ishlayapti!"
    })


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON obyekt yuboring"}), 400

    required = [f for f in FEATURES if not f.startswith("scaled_")]
    missing = [f for f in required if f not in data]
    if missing:
        return jsonify({"error": "Maydonlar yetishmayapti", "missing": missing}), 400

    invalid = [f for f in FEATURES if f in data and type(data[f]) not in (int, float)]
    if invalid:
        return jsonify({"error": "Maydonlar son bo'lishi kerak", "invalid": invalid}), 400

    for name in ("Amount", "Time"):
        data.setdefault("scaled_" + name.lower(), scaled(name, data[name]))

    transaction = pd.DataFrame([data], columns=FEATURES)

    prediction = model.predict(transaction)[0]

    if prediction == 1:
        result = "Firibgarlik"
    else:
        result = "Oddiy tranzaksiya"

    return jsonify({
        "prediction": int(prediction),
        "result": result
    })


if __name__ == "__main__":
    app.run(debug=True)