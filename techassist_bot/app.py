# Flask web interface for TechAssist Bot

from flask import Flask, render_template, request
from bot import TechAssistBot

app = Flask(__name__)
bot = TechAssistBot()

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    # When user submits message
    if request.method == "POST":
        message = request.form["message"]
        response = bot.respond(message)

    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)