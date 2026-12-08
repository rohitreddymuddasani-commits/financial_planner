from flask import Flask, render_template, request
app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/loan", methods=["POST"])
def loan():
    data = request.get_json()
    return data

if __name__ == "__main__":
    app.run(debug=True)
