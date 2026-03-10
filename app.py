from flask import Flask, request, jsonify, render_template
import pickle

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

def extract_features(url):

    length = len(url)
    https = 1 if "https" in url else 0
    dash = 1 if "-" in url else 0

    return [[length, https, dash]]


# หน้าเว็บหลัก
@app.route("/")
def home():
    return render_template("index.html")


# ตรวจ phishing
@app.route("/predict", methods=["POST"])
def predict():

    # รับค่าจาก form ในเว็บ
    url = request.form["url"]

    features = extract_features(url)

    prediction = model.predict(features)[0]

    result = "Phishing" if prediction == 1 else "Safe"

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)