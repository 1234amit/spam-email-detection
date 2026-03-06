from flask import Flask, render_template, request
import pickle

# create flask app
app = Flask(__name__)

# load trained model
model = pickle.load(open("model.pkl", "rb"))

# load vectorizer
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    email = request.form["email"]

    # convert text to vector
    data = vectorizer.transform([email])

    # predict
    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "Spam Email ❌"
    else:
        result = "Not Spam Email ✅"

    return render_template("index.html", prediction_text=result)


if __name__ == "__main__":
    app.run(debug=True)