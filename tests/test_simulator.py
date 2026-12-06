import unittest
import random

from poker.card import Card
from poker.deck import Deck
from poker.simulator import simulate_unknown_opponent_trial, estimate_equity, exact_river_equity

class TestSimulator(unittest.TestCase):

    def test_reproducibility(self):
        cards = [
            Card("A", "Spades"),
            Card("K", "Spades"),
            Card("Q", "Spades"),
            Card("J", "Spades"),
            Card("10", "Spades"),
            Card("3", "Hearts"),
            Card("2", "Diamonds")
        ]

        eq_1 = estimate_equity(cards[:2], cards[2:], 10000, 23)
        eq_2 = estimate_equity(cards[:2], cards[2:], 10000, 23)

        self.assertAlmostEqual(eq_1, eq_2)

    def test_duplicate_cards(self):
        cards = [
            Card("A", "Spades"),
            Card("K", "Spades"),
            Card("Q", "Spades"),
            Card("10", "Spades"),
            Card("10", "Spades"),
            Card("3", "Hearts"),
            Card("2", "Diamonds")
        ]

        with self.assertRaises(ValueError):
            estimate_equity(cards[:2], cards[2:], 10000, 23)
    
    

    def test_invalid_board(self):
        cards = [
            Card("A", "Spades"),
            Card("K", "Spades"),
            Card("3", "Hearts"),
            Card("2", "Diamonds")
        ]

        with self.assertRaises(ValueError):
            estimate_equity(cards[:2], cards[2:], 10000, 23)

    def test_equity_royal_flush(self):
        cards = [
            Card("A", "Spades"),
            Card("K", "Spades"),
            Card("Q", "Spades"),
            Card("J", "Spades"),
            Card("10", "Spades"),
            Card("3", "Hearts"),
            Card("2", "Diamonds")
        ]

        self.assertEqual(estimate_equity(cards[:2], cards[2:], 10000, 23), 1.0)

    def test_equity_bad_hand(self):
        cards = [
            Card("2", "Clubs"),
            Card("7", "Diamonds"),
            Card("A", "Spades"),
            Card("K", "Spades"),
            Card("Q", "Spades"),
            Card("J", "Spades"),
            Card("10", "Spades")
        ]
        self.assertEqual(estimate_equity(cards[:2], cards[2:], 10000, 23), 0.5)

    def test_non_trivial_river_equity_matches_mc(self):
        cards = [
            Card("A", "Clubs"),
            Card("K", "Diamonds"),
            Card("A", "Spades"),
            Card("K", "Hearts"),
            Card("8", "Spades"),
            Card("3", "Clubs"),
            Card("6", "Diamonds"),
        ]
        p1_hole = cards[:2]
        board = cards[2:]

        exact_eq = exact_river_equity(p1_hole, board)
        self.assertGreater(exact_eq, 0.0)
        self.assertLess(exact_eq, 1.0)

        known_set = set(p1_hole) | set(board)
        unseen = [c for c in Deck().cards if c not in known_set]
        rng = random.Random(42)
        num_trials = 20000
        wins = ties = 0
        for _ in range(num_trials):
            outcome = simulate_unknown_opponent_trial(p1_hole, board, unseen, rng=rng)
            if outcome == "p1":
                wins += 1
            elif outcome == "tie":
                ties += 1
        mc_eq = (wins + 0.5 * ties) / num_trials

        self.assertAlmostEqual(mc_eq, exact_eq, delta=0.02)

if __name__ == "__main__":
    unittest.main()