
import os
import requests

from flask import Flask, jsonify, render_template

app = Flask(__name__)

# Read the Quotes API address from an environment variable.
QUOTES_URL = os.environ.get(
    "QUOTES_URL",
    "http://127.0.0.1:5000/quote"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/quote")
def get_quote():
    try:
        response = requests.get(QUOTES_URL, timeout=5)
        response.raise_for_status()
        return jsonify(response.json())

    except requests.RequestException:
        return jsonify({
            "error": "Unable to connect to the Quotes API."
        }), 502


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8080, debug=False)
