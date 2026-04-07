import random
from game_logic import VALID_CHOICES


def get_computer_choice():
    return random.choice(VALID_CHOICES)