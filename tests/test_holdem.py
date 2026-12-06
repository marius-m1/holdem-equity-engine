import unittest

from poker.card import Card
from poker.holdem import evaluate_best_hand

class TestHoldem(unittest.TestCase):

    def test_best_hand_is_straight_flush(self):
        cards = [
            Card("A", "Spades"),
            Card("K", "Spades"),
            Card("Q", "Spades"),
            Card("J", "Spades"),
            Card("10", "Spades"),
            Card("3", "Hearts"),
            Card("2", "Diamonds")
        ]

        score, hand = evaluate_best_hand(cards)

        self.assertEqual(score[0], 8)
        self.assertEqual(len(hand), 5)

    def test_best_hand_uses_community_cards(self):
        cards = [
            Card("2", "Hearts"),
            Card("3", "Diamonds"),
            Card("A", "Clubs"),
            Card("K", "Clubs"),
            Card("Q", "Clubs"),
            Card("J", "Clubs"),
            Card("10", "Clubs")
        ]

        score, hand = evaluate_best_hand(cards)

        self.assertEqual(score[0], 8)

    def test_requires_seven_cards(self):
        cards = [
            Card("A", "Spades"),
            Card("K", "Spades"),
            Card("Q", "Spades"),
            Card("J", "Spades"),
            Card("10", "Spades")
        ]

        with self.assertRaises(ValueError):
            evaluate_best_hand(cards)

if __name__ == "__main__":
    unittest.main()