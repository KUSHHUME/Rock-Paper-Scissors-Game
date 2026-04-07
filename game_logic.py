VALID_CHOICES = ["rock", "paper", "scissors"]

# Rules dictionary (easy to extend)
WIN_RULES = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}


def decide_winner(user_choice, computer_choice):
    user_choice = user_choice.lower()
    computer_choice = computer_choice.lower()

    if user_choice not in VALID_CHOICES:
        return "invalid"

    if user_choice == computer_choice:
        return "tie"

    if WIN_RULES[user_choice] == computer_choice:
        return "win"

    return "lose"