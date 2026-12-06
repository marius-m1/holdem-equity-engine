
import unittest

from poker.card import Card
from poker.hand_evaluator import (
    evaluate_hand,
    is_straight,
    is_flush
)


class TestEvaluator(unittest.TestCase):
    '''
    def test_flush(self):
        cards = [
            Card("2", "Hearts"),
            Card("5", "Hearts"),
            Card("8", "Hearts"),
            Card("10", "Hearts"),
            Card("K", "Hearts")
        ]

        self.assertTrue(is_flush(cards))
        self.assertEqual(evaluate_hand(cards), "Flush")

    def test_not_flush(self):
        cards = [
            Card("2", "Hearts"),
            Card("5", "Hearts"),
            Card("8", "Diamonds"),
            Card("10", "Hearts"),
            Card("13", "Hearts")
        ]

        self.assertFalse(is_flush(cards))

    def test_straight(self):
        cards = [
            Card("2", "Hearts"),
            Card("3", "Diamonds"),
            Card("4", "Clubs"),
            Card("5", "Spades"),
            Card("6", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "Straight")

    def test_ace_low_straight(self):
        cards = [
            Card("A", "Hearts"),
            Card("2", "Diamonds"),
            Card("3", "Clubs"),
            Card("4", "Spades"),
            Card("5", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "Straight")

    def test_ace_high_straight(self):
        cards = [
            Card("A", "Hearts"),
            Card("K", "Diamonds"),
            Card("Q", "Clubs"),
            Card("J", "Spades"),
            Card("10", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "Straight")

    def test_not_straight_with_duplicate_rank(self):
        cards = [
            Card("2", "Hearts"),
            Card("3", "Diamonds"),
            Card("3", "Clubs"),
            Card("4", "Spades"),
            Card("5", "Hearts")
        ]

        self.assertNotEqual(evaluate_hand(cards), "Straight")

    def test_four_of_a_kind(self):
        cards = [
            Card("3", "Hearts"),
            Card("3", "Diamonds"),
            Card("3", "Clubs"),
            Card("3", "Spades"),
            Card("5", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "Four of a kind")

    def test_full_house(self):
        cards = [
            Card("3", "Hearts"),
            Card("3", "Diamonds"),
            Card("3", "Clubs"),
            Card("5", "Spades"),
            Card("5", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "Full house")

    def test_invalid_hand(self):
        cards = [
            Card("3", "Hearts"),
            Card("3", "Diamonds"),
            Card("3", "Clubs"),
            Card("5", "Spades")
        ]
        
        with self.assertRaises(ValueError):
            evaluate_hand(cards)

    def test_straight_flush(self):
        cards = [
            Card("5", "Hearts"),
            Card("6", "Hearts"),
            Card("7", "Hearts"),
            Card("8", "Hearts"),
            Card("9", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "Straight Flush")

    def test_three_of_a_kind(self):
        cards = [
            Card("3", "Hearts"),
            Card("3", "Diamonds"),
            Card("3", "Clubs"),
            Card("6", "Spades"),
            Card("5", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "Three of a kind")

    def test_two_pairs(self):
        cards = [
            Card("3", "Hearts"),
            Card("3", "Diamonds"),
            Card("4", "Clubs"),
            Card("5", "Spades"),
            Card("5", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "Two pairs")

    def test_one_pair(self):
        cards = [
            Card("3", "Hearts"),
            Card("3", "Diamonds"),
            Card("8", "Clubs"),
            Card("7", "Spades"),
            Card("5", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "One pair")

    def test_high_card(self):
        cards = [
            Card("3", "Hearts"),
            Card("8", "Diamonds"),
            Card("A", "Clubs"),
            Card("K", "Spades"),
            Card("J", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), "High card")
    '''

    def test_ace_low_straight_score(self):
        cards = [
            Card("A", "Hearts"),
            Card("2", "Diamonds"),
            Card("3", "Clubs"),
            Card("4", "Spades"),
            Card("5", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), (4, 5))


    def test_ace_high_straight_score(self):
        cards = [
            Card("10", "Hearts"),
            Card("J", "Diamonds"),
            Card("Q", "Clubs"),
            Card("K", "Spades"),
            Card("A", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), (4, 14))


    def test_high_card_score(self):
        cards = [
            Card("A", "Hearts"),
            Card("K", "Diamonds"),
            Card("8", "Clubs"),
            Card("5", "Spades"),
            Card("2", "Hearts")
        ]

        self.assertEqual(evaluate_hand(cards), (0, 14, 13, 8, 5, 2))
    
if __name__ == "__main__":
    unittest.main()
