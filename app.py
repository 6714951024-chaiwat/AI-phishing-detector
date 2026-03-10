from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

def extract_features(url):

    length = len(url)
    https = 1 if "https" in url else 0
    dash = 1 if "-" in url else 0

    return [[length, https, dash]]

@app.route("/")
def home():
    return "AI Phishing Detector Running"

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json
    url = data["url"]

    features = extract_features(url)

    prediction = model.predict(features)[0]

    result = "Phishing" if prediction == 1 else "Safe"

    return jsonify({"result": result})

app.run(host="0.0.0.0", port=5000)