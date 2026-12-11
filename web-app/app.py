"""Web app serves the game pages. Game data comes from the game-logic API"""

import os

from flask import Flask, jsonify

app = Flask(__name__)
app.config["GAME_API_URL"] = os.environ.get("GAME_API_URL", "http://localhost:5001")


@app.route("/health")
def health():
    """Report that the service is up."""
    return jsonify(status="ok")


if __name__ == "__main__":  # pragma: no cover
    app.run(host="0.0.0.0", port=5000)
