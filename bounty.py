import random

NICKNAMES = ["The Bug Hunter", "Captain Semicolon", "The Silent Compiler", "Wi-Fi Thief"]


def make_bounty():
    return random.randint(10, 500) * 1_000_000


def make_nickname():
    return random.choice(NICKNAMES)
