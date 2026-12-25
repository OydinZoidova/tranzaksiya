from flask import Flask, jsonify, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("fraud_model.pkl")

# API = application programming interface

# Flask = framework /

@app.route("/")
def home():
    return jsonify({
        "message": "FraudGuard AI API ishlayapti!"
    })


@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    transaction = pd.DataFrame([data])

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