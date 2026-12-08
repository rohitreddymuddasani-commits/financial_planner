from flask import Flask, render_template, request
from calculations import monthly_payments, interest

# Create the Flask application
app = Flask(__name__)

# Home page: sent when the browser requests "/"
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
    interest_payment = interest(amount, annual_rate, years)
    return {"monthly_payment" : round(payment, 2),
            "total_interest" : round(interest_payment, 2)}

if __name__ == "__main__":
    app.run(debug=True)
