"""Web app serves the game pages. Game data comes from the game-logic API"""

import os

from flask import Flask, render_template

app = Flask(__name__)
app.config["GAME_API_URL"] = os.environ.get("GAME_API_URL", "http://localhost:5001")


@app.route("/")
def index():
    """Show the home page"""
    return render_template("index.html")


@app.route("/game")
def game():
    """Show the game board"""
    return render_template("game.html")


@app.route("/leaderboard")
def leaderboard():
    """Show the high scores"""
    return render_template("leaderboard.html")


@app.route("/rules")
def rules():
    """Show how to play"""
    return render_template("rules.html")


if __name__ == "__main__":  # pragma: no cover
    app.run(host="0.0.0.0", port=5000)
