"""Game API placeholder. Routes will be added in the routes task"""

from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/check")
def check():
    """Report that the service is up"""
    return jsonify(status="ok")


if __name__ == "__main__":  # pragma: no cover
    app.run(host="0.0.0.0", port=5001)
