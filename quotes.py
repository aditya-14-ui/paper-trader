import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "sample_prices.csv"

def _load():
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        return {row["symbol"].upper(): row for row in csv.DictReader(f)}

def get_quote(symbol):
    """Return a dict with symbol, name, price, or None if unknown."""
    row = _load().get(symbol.strip().upper())
    if row is None:
        return None
    return {"symbol": row["symbol"], "name": row["name"], "price": float(row["price"])}

def list_symbols():
    return sorted(_load().keys())