from collections import Counter

def is_flush(cards):
    return all(
        cards[i].suit == cards[0].suit
        for i in range(1, 5)
    )

def is_straight(ranks):
    if len(set(ranks)) != 5:
        return False

    if ranks == [14, 5, 4, 3, 2]:
        return True
    
    return all(
        ranks[i] - ranks[i-1] == -1
        for i in range(1, 5)
    )



def evaluate_hand(cards):

    if (len(cards) != 5):
        raise ValueError("A hand must contain exactly 5 cards")

    rank_values = {
            "2":2, "3":3, "4":4, "5":5, "6":6, "7":7, "8":8, 
            "9":9, "10":10, "J":11, "Q":12, "K":13, "A":14
        }
    
    ranks = [rank_values[card.rank] for card in cards]
    ranks.sort(reverse=True)

    counts = Counter(ranks)

    frequencies = sorted(counts.values(), reverse=True)

    is_str = is_straight(ranks)
    is_flu = is_flush(cards)

    if is_str and is_flu:
        straight_high = 5 if set(ranks) == {14, 2, 3, 4, 5} else ranks[0]
        return (8, straight_high)

    if frequencies[0] == 4:
        four = max(rank for rank, count in counts.items() if count == 4)
        kicker = max(rank for rank, count in counts.items() if count == 1)
        return (7, four, kicker)

    if frequencies == [3, 2]:
        three = max(rank for rank, count in counts.items() if count == 3)
        pair = max(rank for rank, count in counts.items() if count == 2)
        return (6, three, pair)

    if is_flu:
        return (5, *ranks)

    if is_str:
        straight_high = 5 if set(ranks) == {14, 2, 3, 4, 5} else ranks[0]
        return (4, straight_high)
    
    if frequencies[0] == 3:
        three = max(rank for rank, count in counts.items() if count == 3)
        kickers = sorted(
            [rank for rank, count in counts.items() if count == 1],
            reverse=True
            )
        return (3, three, *kickers)

    if frequencies == [2, 2, 1]:
        pairs = sorted(
            [rank for rank, count in counts.items() if count == 2],
            reverse=True
            )
        kicker = max(rank for rank, count in counts.items() if count == 1)
        return (2, *pairs, kicker)

    if frequencies[0] == 2:
        pair = max(rank for rank, count in counts.items() if count == 2)
        kickers = sorted(
            [rank for rank, count in counts.items() if count == 1],
            reverse=True
            )
        return (1, pair, *kickers)

    return (0, *ranks)