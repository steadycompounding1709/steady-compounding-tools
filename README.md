# Steady Compounding Tools

Small, open-source investing tools from [Steady Compounding](https://www.steadycompounding.com), by Thomas Chua, author of *The Lunch Break Investor*.

The idea is simple: invest like an owner, build lasting wealth, and let time do the heavy lifting. These tools show the maths behind that idea. No forecasts, no promises.

## Compound growth calculator

Shows what steady monthly investing can become over time, year by year: what you put in, what growth added, and the balance.

```bash
python compound_growth.py
python compound_growth.py --start 10000 --monthly 500 --return-pct 8 --years 20
```

Example: start with 10,000, add 500 a month, assume 8% a year for 20 years. You put in 130,000. Growth does the rest.

This is maths, not a forecast. Real returns vary year to year, and past performance does not guarantee future results. This is education, not financial advice.

## Tests

```bash
python -m pytest tests/
```

## Licence

MIT. Use it, share it, build on it.
