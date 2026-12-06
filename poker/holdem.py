from itertools import combinations
from poker.hand_evaluator import evaluate_hand

def evaluate_best_hand(cards):
    if len(cards) != 7:
        raise ValueError("Exactly 7 cards are required")

    card_ids = [(card.rank, card.suit) for card in cards]

    if len(set(card_ids)) != 7:
        raise ValueError("Duplicate cards are not allowed")

    best_score = None
    best_hand = None

    for hand in combinations(cards, 5):
        score = evaluate_hand(list(hand))

        if best_score is None or score > best_score:
            best_score = score
            best_hand = hand

    return best_score, best_hand