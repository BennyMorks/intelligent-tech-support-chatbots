from flask import Flask, render_template, request
from bot import SmartSupportBot

app = Flask(__name__)
bot = SmartSupportBot()

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        message = request.form["message"]
        error = bot.detect_error(message)
        solution = bot.suggest_solution(error)
        response = f"{error} → {solution}"

    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True, port=5001)