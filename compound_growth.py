"""Compound growth calculator from Steady Compounding.

Shows what steady monthly investing can become over time.
No forecasts, no promises. Just the maths, so you can see
what time and consistency do.

Run it:
    python compound_growth.py
    python compound_growth.py --start 10000 --monthly 500 --return-pct 8 --years 20
"""

import argparse


def compound_growth(start, monthly, annual_return_pct, years):
    """Return a year-by-year breakdown of compound growth.

    Contributions are added monthly. Growth is applied monthly
    at annual_return_pct / 12, a simple and clear approximation.
    """
    if start < 0 or monthly < 0:
        raise ValueError("Amounts cannot be negative.")
    if years <= 0:
        raise ValueError("Years must be at least 1.")

    monthly_rate = annual_return_pct / 100 / 12
    balance = float(start)
    contributed = float(start)
    rows = []

    for year in range(1, years + 1):
        for _ in range(12):
            balance = balance * (1 + monthly_rate) + monthly
            contributed += monthly
        rows.append({
            "year": year,
            "contributed": round(contributed, 2),
            "balance": round(balance, 2),
            "growth": round(balance - contributed, 2),
        })
    return rows


def format_table(rows):
    lines = [
        f"{'Year':>4}  {'You put in':>14}  {'Growth':>14}  {'Balance':>14}",
        "-" * 54,
    ]
    for row in rows:
        lines.append(
            f"{row['year']:>4}  {row['contributed']:>14,.2f}  "
            f"{row['growth']:>14,.2f}  {row['balance']:>14,.2f}"
        )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Compound growth calculator")
    parser.add_argument("--start", type=float, default=10000,
                        help="Starting amount (default 10000)")
    parser.add_argument("--monthly", type=float, default=500,
                        help="Monthly contribution (default 500)")
    parser.add_argument("--return-pct", type=float, default=8,
                        help="Assumed annual return in percent (default 8)")
    parser.add_argument("--years", type=int, default=20,
                        help="Number of years (default 20)")
    args = parser.parse_args()

    rows = compound_growth(args.start, args.monthly, args.return_pct, args.years)
    print(format_table(rows))
    final = rows[-1]
    print()
    print(f"After {args.years} years: you put in {final['contributed']:,.2f}, "
          f"growth added {final['growth']:,.2f}, balance {final['balance']:,.2f}.")
    print("This is maths, not a forecast. Real returns vary year to year.")


if __name__ == "__main__":
    main()
