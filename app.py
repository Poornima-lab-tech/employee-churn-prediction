from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    age = int(request.form["age"])
    income = int(request.form["income"])
    years = int(request.form["years"])

    prediction = model.predict([[age,income,years]])
    prob = model.predict_proba([[age,income,years]])

    probability = round(max(prob[0])*100,2)

    if prediction[0] == "Yes":
        result = "Employee may leave the company"
    else:
        result = "Employee likely to stay"

    return render_template(
        "index.html",
        prediction_text=result,
        probability="Prediction Confidence: " + str(probability) + "%"
    )

if __name__ == "__main__":
    app.run(debug=True)