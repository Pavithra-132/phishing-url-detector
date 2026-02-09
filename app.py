from flask import Flask, render_template, request
import pickle
from feature_extraction import extract_features

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        url = request.form["url"]
        features = [extract_features(url)]
        result = model.predict(features)[0]

        prediction = "Safe URL ✅" if result == 1 else "Phishing URL ⚠️"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)