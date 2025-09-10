from flask import Flask,request, url_for, redirect, render_template, jsonify
from pycaret.regression import *
import pandas as pd
import pickle
import numpy as np

app = Flask(__name__)

model = load_model('deployment_28042020')
cols = ['age', 'sex', 'bmi', 'children', 'smoker', 'region']

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/predict', methods=['POST'])
def predict():
    # Collect and cast form inputs
    input_data = {col: request.form[col] for col in cols}
    input_data["age"] = int(input_data["age"])
    input_data["bmi"] = float(input_data["bmi"])
    input_data["children"] = int(input_data["children"])

    data_unseen = pd.DataFrame([input_data])

    prediction_df = predict_model(model, data=data_unseen, round=0)

    # Handle PyCaret v2.x vs v3.x column names
    if "Label" in prediction_df.columns:
        prediction_value = prediction_df["Label"].iloc[0]
    elif "prediction_label" in prediction_df.columns:
        prediction_value = prediction_df["prediction_label"].iloc[0]
    else:
        raise ValueError(f"Unexpected prediction output columns: {prediction_df.columns}")

    return render_template("home.html", pred=f"Expected Bill will be {prediction_value}")


@app.route('/predict_api', methods=['POST'])
def predict_api():
    data = request.get_json(force=True)

    if "age" in data: data["age"] = int(data["age"])
    if "bmi" in data: data["bmi"] = float(data["bmi"])
    if "children" in data: data["children"] = int(data["children"])

    data_unseen = pd.DataFrame([data])

    prediction_df = predict_model(model, data=data_unseen)

    if "Label" in prediction_df.columns:
        output = prediction_df["Label"].iloc[0]
    elif "prediction_label" in prediction_df.columns:
        output = prediction_df["prediction_label"].iloc[0]
    else:
        raise ValueError(f"Unexpected prediction output columns: {prediction_df.columns}")

    return jsonify({"prediction": output})


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
