from flask import Flask, render_template, request
from calculations import monthly_payments, interest, rule_of_72, years_to_double


# Create the Flask application
app = Flask(__name__)

@app.errorhandler(ValueError)
def handle_value_error(error):
    return {"error": str(error)}, 400

# Home page: sent when the browser requests "/"
@app.route("/")
def home():
    return render_template("index.html")

# Code for the Rule of 72 calculator
@app.route("/api/rule72", methods = ["POST"])
def rule72():
    data = request.get_json()
    annual_return = float(data["annual_return"])
    years_rule = rule_of_72(annual_return)
    years_exact = years_to_double(annual_return)
    return {"years_rule" : round(years_rule, 2),
            "years_exact" : round(years_exact, 2)}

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
