class ScoreBoard:
    def __init__(self):
        self.user_score = 0
        self.computer_score = 0

    def update(self, result):
        if result == "win":
            self.user_score += 1
        elif result == "lose":
            self.computer_score += 1

    def get_scores(self):
        return {
            "user_score": self.user_score,
            "computer_score": self.computer_score
        }

    def reset(self):
        self.user_score = 0
        self.computer_score = 0