from flask import Flask, request, jsonify, render_template
from game_logic import decide_winner, VALID_CHOICES
from computer_choice import get_computer_choice
from score import ScoreBoard

app = Flask(__name__)

# Create single scoreboard instance
scoreboard = ScoreBoard()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/play", methods=["POST"])
def play():
    data = request.get_json()

    # Validation
    if not data or "user_choice" not in data:
        return jsonify({"error": "user_choice is required"}), 400

    user_choice = data["user_choice"].lower()

    if user_choice not in VALID_CHOICES:
        return jsonify({
            "error": "Invalid choice",
            "valid_choices": VALID_CHOICES
        }), 400

    # Game logic
    computer_choice = get_computer_choice()
    result = decide_winner(user_choice, computer_choice)

    # Update score
    scoreboard.update(result)

    return jsonify({
        "user_choice": user_choice,
        "computer_choice": computer_choice,
        "result": result,
        "scores": scoreboard.get_scores()
    })


@app.route("/reset", methods=["POST"])
def reset():
    scoreboard.reset()
    return jsonify({"message": "Score reset successfully"})


if __name__ == "__main__":
    app.run(debug=True)