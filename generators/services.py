import random

LUCKY_DAY_MIN = 1
LUCKY_DAY_MAX = 31
LUCKY_DAY_COUNT = 7
MAX_SHARED_NUMBERS = 1

def generate_single_game():
    numbers = random.sample(range(LUCKY_DAY_MIN, LUCKY_DAY_MAX + 1), k=LUCKY_DAY_COUNT)
    return sorted(numbers)

def games_are_too_similar(game_a, game_b):
    shared_numbers = set(game_a) & set(game_b)
    return len(shared_numbers) > MAX_SHARED_NUMBERS

def is_game_valid_for_list(new_game, existing_games):
    for existing_game in existing_games:
        if games_are_too_similar(new_game, existing_game):
            return False
    return True

def generate_lucky_day_games(quantity):
    games = []
    max_attempts = quantity * 100
    attempts = 0
    while len(games) < quantity:
        attempts += 1
        if attempts > max_attempts:
            raise ValueError(f"Não foi possível gerar {quantity} jogos válidos.")
        new_game = generate_single_game()
        if is_game_valid_for_list(new_game, games):
            games.append(new_game)
    return games