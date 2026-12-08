from flask import Flask, render_template, request
from calculations import monthly_payments

# Start the flask server
app = Flask(__name__)

# Return the home page as soon as the app is started
@app.route("/")
def home():
    return render_template("index.html")

# Code for the loan page
@app.route("/api/loan", methods=["POST"])
def loan():
    data = request.get_json()
    amount = float(data["amount"])
    annual_rate = float(data["annual_rate"])
    years = float(data["years"])
    payment = monthly_payments(amount, annual_rate, years)
    return {"monthly_payment" : payment}

if __name__ == "__main__":
    app.run(debug=True)
