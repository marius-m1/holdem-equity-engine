from poker.card import Card
from poker.simulator import estimate_equity
from poker.strategy import required_equity, call_ev, recommend_action

VALID_RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "t", "j", "q", "k", "a")
VALID_SUITS = ("h", "s", "d", "c")

to_suit = {
    "h" : "Hearts",
    "s" : "Spades",
    "d" : "Diamonds",
    "c" : "Clubs"
}

to_rank = {
    "2" : "2", "3" : "3", "4" : "4", "5" : "5", "6" : "6", "7" : "7", "8" : "8", 
    "9" : "9", "10" : "10", "t" : "10", "j" : "J", "q" : "Q", "k" : "K", "a" : "A"
}

def parse_card(
    text: str
) -> Card:
    cleaned = text.strip().lower()

    if cleaned == "":
        raise ValueError("The string is empty")
    if cleaned[-1] not in VALID_SUITS:
        raise ValueError("The suit is not valid")
    if cleaned[:-1] not in VALID_RANKS:
        raise ValueError("The rank is not valid")

    return Card(to_rank[cleaned[:-1]], to_suit[cleaned[-1]])

def parse_cards(
    text: str
) -> list[Card]:
    text = text.replace(",", " ").split()
    parced_cards = [parse_card(c) for c in text]

    return parced_cards

def evaluate_spot(
    hole_text: str,
    board_text: str,
    pot: float,
    call_amount: float,
    num_opponents: int = 1,
    num_trials: int = 20000,
    seed: int | None = None,
) -> dict[str, float | str]:
    
    p1_hole = parse_cards(hole_text)
    board = parse_cards(board_text)

    if len(p1_hole) != 2:
        raise ValueError("Player 1 must have exactly 2 cards")
    if len(board) not in [0, 3, 4, 5]:
        raise ValueError("Board must have exactly 0, 3, 4 or 5 cards")
    if pot < 0 or call_amount < 0:
        raise ValueError("The pot and the call amount must be non-negative")
    if num_opponents < 1 or num_opponents > 9:
        raise ValueError("The number of opponents must between 1 and 9")
    if num_trials < 1:
        raise ValueError("The number of trials must be positive")

    equity = estimate_equity(
        p1_hole=p1_hole,
        board=board,
        num_trials=num_trials,
        seed=seed,
        num_opponents=num_opponents,
    )
    req_equity = required_equity(pot=pot, call_amount=call_amount)
    ev = call_ev(equity=equity, pot=pot, call_amount=call_amount)
    action = recommend_action(equity=equity, pot=pot, call_amount=call_amount)

    return {
        "equity": equity,
        "required_equity": req_equity,
        "call_ev": ev,
        "action": action,
    }

def _prompt_float(label: str) -> float:
    return float(input(label).strip())


def _prompt_int(label: str) -> int:
    return int(input(label).strip())


def main() -> None:
    print("Poker Passive Spot Evaluator (Ctrl+C or 'q' at hole cards to quit)")
    while True:
        hole_text = input("\nHole cards (e.g. 'As Kh'): ").strip()
        if hole_text.lower() in {"q", "quit", "exit"}:
            break

        board_text = input("Board cards (blank for preflop, e.g. 'Qd Jc 2s'): ").strip()
        try:
            pot = _prompt_float("Current pot: ")
            call_amount = _prompt_float("Amount to call (0 for check): ")
            num_opponents = _prompt_int("Number of opponents (1-9): ")
            num_trials = _prompt_int("Monte Carlo trials (e.g. 20000): ")

            result = evaluate_spot(
                hole_text=hole_text,
                board_text=board_text,
                pot=pot,
                call_amount=call_amount,
                num_opponents=num_opponents,
                num_trials=num_trials,
            )
        except ValueError as exc:
            print(f"Input error: {exc}")
            continue

        print(
            f"Equity: {result['equity']:.2%} | "
            f"Required: {result['required_equity']:.2%} | "
            f"Call EV: {result['call_ev']:+.2f} | "
            f"Action: {str(result['action']).upper()}"
        )


if __name__ == "__main__":
    main()