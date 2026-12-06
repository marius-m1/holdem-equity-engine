VALID_RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")
VALID_SUITS = ("Hearts", "Spades", "Diamonds", "Clubs")


class Card:
    def __init__(self, rank: str, suit: str) -> None:
        if rank not in VALID_RANKS:
            raise ValueError(f"Invalid rank: {rank!r}")
        if suit not in VALID_SUITS:
            raise ValueError(f"Invalid suit: {suit!r}")
        self.rank = rank
        self.suit = suit

    def __str__(self) -> str:
        return f"{self.rank} of {self.suit}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self.rank == other.rank and self.suit == other.suit

    def __hash__(self) -> int:
        return hash((self.rank, self.suit))