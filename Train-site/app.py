from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/trains")
def trains():
    return render_template("trains.html")

@app.route("/delay-repay")
def delay_repay():
    return render_template("delay-repay.html")

@app.route("/methodology")
def methodology():
    return render_template("methodology.html")