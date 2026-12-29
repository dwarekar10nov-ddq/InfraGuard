
from flask import Flask, jsonify
import random

app = Flask(__name__)

quotes = [
    "Success is the sum of small efforts repeated daily.",
    "Great things take time and patience.",
    "Never stop learning and improving.",
    "Every expert was once a beginner.",
    "Your future is created by what you do today."
]


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "quotes-api"
    })


@app.route("/quote", methods=["GET"])
def get_quote():
    return jsonify({
        "quote": random.choice(quotes)
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
