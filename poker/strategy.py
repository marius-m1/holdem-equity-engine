def call_ev(
    equity: float,
    pot: float,
    call_amount: float
) -> float:
    if not (0.0 <= equity <= 1.0):
        raise ValueError("Equity must be between 0.0 and 1.0")
    if pot < 0 or call_amount < 0:
        raise ValueError("Pot and call amount must be non-negative")
    return equity * (pot + call_amount) - call_amount

def required_equity(
    pot: float,
    call_amount: float
) -> float:
    if pot < 0 or call_amount < 0:
        raise ValueError("Pot and call amount must be non-negative")

    if pot + call_amount == 0:
        return 0
 
    return call_amount / (pot + call_amount)

def recommend_action(
    equity: float,
    pot: float,
    call_amount: float
) -> str:
    if call_amount == 0:
        return "check"
    if call_ev(equity, pot, call_amount) > 0:
        return "call"
    return "fold"