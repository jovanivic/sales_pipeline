from datetime import datetime
from etl import clean_up, parseit, dupe


def check_clean_up():
    assert clean_up("$1,234.50") == 1234.5


def check_parseit():
    assert parseit("2026-01-05") == datetime(2026, 1, 5)
    assert parseit("01/05/2026") == datetime(2026, 1, 5)


def check_dupe():
    rows = [
        {"order_id": 1, "price": 5},
        {"order_id": 1, "price": 9},
        {"order_id": 2, "price": 7},
    ]
    result = dupe(rows)
    assert len(result) == 2
    assert result[0]["price"] == 5

def test_text():
    assert clean_up("abc") is None
    assert clean_up("12.5%") is None

import pandas as pd
from etl import build_summary


def test_build_summary_uses_quantity():
    df = pd.DataFrame({"quantity": [2, 1], "new_price": [19.99, 45.0]})
    summary = build_summary(df)
    assert round(summary["total_revenue"][0], 2) == 84.98
