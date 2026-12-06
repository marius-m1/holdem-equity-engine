import random
from itertools import combinations

from poker.card import Card
from poker.deck import Deck
from poker.holdem import evaluate_best_hand


def simulate_unknown_opponent_trial(
    p1_hole: list[Card],
    board: list[Card],
    unseen: list[Card],
    rng: random.Random | None = None,
    num_opponents: int = 1
) -> float:

    if len(p1_hole) != 2:
        raise ValueError("Player 1 must have exactly 2 cards")
    if len(board) not in (0, 3, 4, 5):
        raise ValueError("Board must have 0, 3, 4 or 5 cards")
    if 1 > num_opponents or num_opponents > 9:
        raise ValueError("The number of opponents should be between 1 and 9")

    needed_board = 5 - len(board)
    total_to_draw = 2 * num_opponents + needed_board

    if len(unseen) < total_to_draw:
        raise ValueError("Not enough unseen cards remaining to complete the trial")
    if len(set(unseen)) != len(unseen):
        raise ValueError("Duplicate cards are not allowed in unseen cards")

    known_set = set(p1_hole) | set(board)
    if any(card in known_set for card in unseen):
        raise ValueError("Unseen cards cannot overlap with known cards")
    
    sampler = rng if rng is not None else random

    drawn = sampler.sample(unseen, total_to_draw)

    opponents_hole = []
    for i in range(num_opponents):
        opponents_hole.append(drawn[i*2 : (i + 1)*2])
    full_board = [*board, *drawn[num_opponents*2:]]

    scores = [evaluate_best_hand([*p1_hole, *full_board])[0]]
    for i in range(num_opponents):
        scores.append(evaluate_best_hand([*opponents_hole[i], *full_board])[0])

    ties = 0

    for i in range(1, num_opponents+1):
        if scores[i] > scores[0]:
            return 0
        elif scores[i] == scores[0]:
            ties += 1

    return 1.0/(ties+1)
    

def exact_river_equity(
    p1_hole: list[Card],
    board: list[Card],
    unseen: list[Card] | None = None
) -> float:

    if len(p1_hole) != 2:
        raise ValueError("Player 1 must have exactly 2 cards")
    if len(board) != 5:
        raise ValueError("Board must have exactly 5 cards")
    if unseen != None and len(unseen) != 45:
        raise ValueError("There must be exactly 45 unseen cards")
    
    known_cards = [*p1_hole, *board]
    known_set = set(known_cards)

    if unseen is None:
        unseen = [card for card in Deck().cards if card not in known_set]

    known_cards = [*known_cards, *unseen]
    known_set = set(known_cards)

    if len(known_set) != len(known_cards):
        raise ValueError("Duplicate cards are not allowed")

    wins, ties, total = 0, 0, 0

    p1_score, _ = evaluate_best_hand([*p1_hole, *board])

    for p2_hole in combinations(unseen, 2):
        p2_score, _ = evaluate_best_hand([*p2_hole, *board])
        total += 1
        if p1_score > p2_score:
            wins += 1
        elif p1_score == p2_score:
            ties += 1

    equity = (wins + ties/2) / total
    return equity


def estimate_equity(
    p1_hole: list[Card], 
    board: list[Card],
    num_trials: int = 1, 
    seed: int | None = None,
    num_opponents: int = 1
) -> float:

    if num_trials <= 0:
        raise ValueError("num_trials must be a positive integer") 
    if 1 > num_opponents or num_opponents > 9:
        raise ValueError("The number of opponents should be between 1 and 9")
    
    known_cards = [*p1_hole, *board]
    known_set = set(known_cards)
    if len(known_set) != len(known_cards):
        raise ValueError("Duplicate cards are not allowed")

    unseen = [card for card in Deck().cards if card not in known_set]

    if len(board) == 5 and num_opponents == 1:
        return exact_river_equity(p1_hole, board, unseen)

    rng = random.Random(seed)
    wins = 0

    for _ in range(num_trials):
        result = simulate_unknown_opponent_trial(p1_hole, board, unseen, rng = rng, num_opponents = num_opponents)

        wins += result

    equity = wins / num_trials
    return equity