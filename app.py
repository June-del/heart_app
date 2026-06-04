from flask import Flask, request, render_template
import pickle
import pandas as pd

# Load the trained model
model = pickle.load(open("model.pkl", "rb"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    # Collect form values
    input_data = {key: request.form[key] for key in request.form}
    df = pd.DataFrame([input_data])
    df = pd.get_dummies(df)

    # Align with training columns
    trained_cols = model.feature_names_in_
    df = df.reindex(columns=trained_cols, fill_value=0)

    prediction = model.predict(df)[0]
    result = "Heart Disease Detected ❤️" if prediction == 1 else "No Heart Disease 💚"

    return render_template("index.html", prediction_text=f"Prediction: {result}")

if __name__ == "__main__":
    print("🚀 Flask server starting...")
    app.run(debug=True, host="0.0.0.0", port=5000)
