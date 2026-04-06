# app.py - Module 10 - Flask Application
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    # Replace with your full name
    name = "John Kirima"
    return render_template("index.html", name=name)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/search", methods=["POST"])
def search():
    q = request.form.get("q", "")
    return render_template("index.html", name=f"Search results for: {q}")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
