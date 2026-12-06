import random
from poker.card import Card

class Deck:
    def __init__(self):
        self.cards = []
        suits = ["Hearts", "Spades", "Diamonds", "Clubs"]
        ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

        for rank in ranks:
            for suit in suits:
                self.cards.append(Card(rank, suit))

    def shuffle(self):
        random.shuffle(self.cards)
        pass

    def draw(self):
        if not self.cards:
            raise ValueError("The deck is empty!")

        return self.cards.pop()
