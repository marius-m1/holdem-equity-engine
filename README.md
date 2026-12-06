# Hold'em Equity & EV Engine

A modular Python engine for Texas Hold'em hand evaluation, equity estimation, and passive expected-value (`EV`) decision support.

## Features

- **7-Card Hand Evaluation:** Evaluates Texas Hold'em hands over 5-card combinations (`poker/holdem.py`).
- **Equity Estimation (`poker/simulator.py`):**
  - Exact enumeration over all unseen two-card opponent combinations on heads-up rivers (`num_opponents == 1`, 5 board cards).
  - Seeded Monte Carlo simulation across `1–9` opponents with even pot splitting on ties (`1 / num_winners`).
- **Passive EV Strategy (`poker/strategy.py`):** Calculates pot-odds break-even equity, expected value of calling, and passive actions (`fold`, `check`, `call`).
- **Shorthand Parser & CLI (`poker/parser.py`, `poker/cli.py`):** Parses card strings such as `As`, `Kh`, `Td`, or `10d` and evaluates live spots interactively.

## Getting Started

Run commands from the project root directory:

```powershell
py -m poker.cli
```

Run unit tests:

```powershell
py -m unittest discover -s tests -p "test*.py"
```

> **Note:** The test suite may be outdated relative to recent code changes and will be updated in a future commit.

## Mathematical Model

Let $P$ be the current pot size, $C$ be the amount required to call, and $E \in [0, 1]$ be estimated pot-share equity (where a $k$-way tie awards $\frac{1}{k}$ of the pot to each tied player):

- **Required Equity (Pot Odds):**
  $$E_{\text{req}} = \begin{cases} 0.0 & \text{if } P + C = 0 \\ \frac{C}{P + C} & \text{otherwise} \end{cases}$$

- **Expected Value of Calling:**
  $$\text{EV}_{\text{call}} = E(P + C) - C$$

- **Passive Decision Rule:**
  - Return `"check"` when $C = 0$.
  - Return `"call"` when $\text{EV}_{\text{call}} > 0$ (equivalently $E > E_{\text{req}}$ for $C > 0$).
  - Return `"fold"` otherwise.

## Assumptions & Scope (v1)

- **Passive actions only:** v1 evaluates checking, calling, and folding; betting, raising, and fold equity are outside scope.
- **Uniform unknown hands:** Unseen opponent hole cards are sampled uniformly at random from remaining deck cards rather than weighted by preflop/postflop ranges or blockers.
- **Monte Carlo variance:** Multi-opponent and non-river estimates are approximations that converge as trial count increases.

## Planned Extensions

- Update and expand unit tests in `tests/` to match current module signatures and edge cases.
- Opponent range filtering and card removal (blockers).
- Raise sizing, fold equity, and multi-street EV modeling.