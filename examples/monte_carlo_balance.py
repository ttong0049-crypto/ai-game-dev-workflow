"""Monte Carlo combat-balance simulator.

Simulates turn-based 1v1 fights thousands of times so balance problems
(runaway win rates, one-shot kills, endless stalls) show up in a table
before they show up in playtests. Standard library only.

Usage:
    python monte_carlo_balance.py
    python monte_carlo_balance.py --runs 10000 --seed 42 --csv results.csv
    python monte_carlo_balance.py --attacker-attack 18 --defender-hp 140
"""

from __future__ import annotations

import argparse
import csv
import random
import statistics
import sys
from dataclasses import dataclass


@dataclass
class Fighter:
    name: str
    hp: float
    attack: float
    defense: float = 0.0
    crit_rate: float = 0.1
    crit_multiplier: float = 1.8
    variance: float = 0.15  # damage rolls within +/- this fraction


def roll_damage(attacker: Fighter, defender: Fighter, rng: random.Random) -> float:
    base = max(1.0, attacker.attack - defender.defense)
    spread = base * attacker.variance
    damage = rng.uniform(base - spread, base + spread)
    if rng.random() < attacker.crit_rate:
        damage *= attacker.crit_multiplier
    return damage


def simulate_fight(a: Fighter, b: Fighter, rng: random.Random,
                   max_turns: int = 200) -> tuple[str, int]:
    """Return (winner_name or 'draw', turns_taken). A attacks first."""
    hp = {a.name: a.hp, b.name: b.hp}
    fighters = (a, b)
    for turn in range(1, max_turns + 1):
        attacker, defender = fighters[(turn - 1) % 2], fighters[turn % 2]
        hp[defender.name] -= roll_damage(attacker, defender, rng)
        if hp[defender.name] <= 0:
            return attacker.name, turn
    return "draw", max_turns


def run_simulation(a: Fighter, b: Fighter, runs: int, seed: int) -> dict:
    rng = random.Random(seed)
    wins = {a.name: 0, b.name: 0, "draw": 0}
    turns: list[int] = []
    for _ in range(runs):
        winner, taken = simulate_fight(a, b, rng)
        wins[winner] += 1
        turns.append(taken)
    turns.sort()
    return {
        "runs": runs,
        "seed": seed,
        "attacker": a.name,
        "defender": b.name,
        "attacker_win_rate": wins[a.name] / runs,
        "defender_win_rate": wins[b.name] / runs,
        "draw_rate": wins["draw"] / runs,
        "avg_turns": statistics.mean(turns),
        "median_turns": statistics.median(turns),
        "p90_turns": turns[int(len(turns) * 0.9)],
    }


def format_report(result: dict) -> str:
    lines = [
        f"{result['attacker']} vs {result['defender']} "
        f"({result['runs']} fights, seed {result['seed']})",
        f"  attacker win rate : {result['attacker_win_rate']:.1%}",
        f"  defender win rate : {result['defender_win_rate']:.1%}",
        f"  draw rate         : {result['draw_rate']:.1%}",
        f"  turns avg/median/p90: {result['avg_turns']:.1f} / "
        f"{result['median_turns']:.0f} / {result['p90_turns']:.0f}",
    ]
    rate = result["attacker_win_rate"]
    if rate > 0.65:
        lines.append("  WARNING: attacker wins >65% - check first-move advantage "
                     "or attack/defense gap")
    if result["draw_rate"] > 0.05:
        lines.append("  WARNING: >5% draws - damage output may be too low "
                     "to end fights")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--attacker-hp", type=float, default=100)
    parser.add_argument("--attacker-attack", type=float, default=14)
    parser.add_argument("--defender-hp", type=float, default=100)
    parser.add_argument("--defender-attack", type=float, default=12)
    parser.add_argument("--defense", type=float, default=2)
    parser.add_argument("--csv", help="also write the result row to this CSV file")
    args = parser.parse_args(argv)

    attacker = Fighter("attacker", hp=args.attacker_hp,
                       attack=args.attacker_attack, defense=args.defense)
    defender = Fighter("defender", hp=args.defender_hp,
                       attack=args.defender_attack, defense=args.defense)
    result = run_simulation(attacker, defender, args.runs, args.seed)
    print(format_report(result))

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(result))
            writer.writeheader()
            writer.writerow(result)
        print(f"wrote {args.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
