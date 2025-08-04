from flask import Flask, render_template, request, jsonify, redirect
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app)
# Load trained models
with open("disease_predictor_model.pkl", "rb") as model_file:
    model = pickle.load(model_file)

with open("label_encoder.pkl", "rb") as encoder_file:
    label_encoder = pickle.load(encoder_file)

@app.route("/")
def home():
    return redirect("http://localhost:8000/index.php")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json["features"]
        data = np.array(data).reshape(1, -1)
        prediction = model.predict(data)
        predicted_label = label_encoder.inverse_transform(prediction)[0]

        return jsonify({"prediction": predicted_label})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
