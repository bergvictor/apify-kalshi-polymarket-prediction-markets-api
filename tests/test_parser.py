"""Unit tests for Kalshi & Polymarket unified market normalizer and filters."""
from src.parser import matches_filters, normalize_kalshi_market, normalize_polymarket_market


def test_normalize_kalshi_market() -> None:
    event = {"event_ticker": "KXFED-26DEC", "series_ticker": "KXFED", "title": "Fed interest rate decision", "category": "Economics"}
    market = {
        "ticker": "KXFED-26DEC-CUT25",
        "event_ticker": "KXFED-26DEC",
        "title": "Will the Fed cut rates by 25 bps?",
        "yes_sub_title": "Cut 25 bps",
        "yes_bid_dollars": "0.6200",
        "yes_ask_dollars": "0.6600",
        "volume_24h_fp": "125000.5",
        "volume_fp": "980000",
        "open_interest_fp": "410000",
        "close_time": "2026-12-18T19:00:00Z",
    }
    row = normalize_kalshi_market(event, market)
    assert row["exchange"] == "kalshi"
    assert row["yesPrice"] == 0.64
    assert row["noPrice"] == 0.36
    assert row["yesPct"] == 64.0
    assert row["spreadCents"] == 4.0
    assert row["volume24hUsd"] == 125000.5
    assert row["liquidityUsd"] == 410000.0
    assert row["url"] == "https://kalshi.com/markets/kxfed/kxfed-26dec"


def test_normalize_polymarket_market() -> None:
    raw = {
        "id": "559651",
        "question": "Will Bitcoin reach $150k before 2027?",
        "outcomePrices": '["0.38", "0.62"]',
        "outcomes": '["Yes", "No"]',
        "bestBid": 0.37,
        "bestAsk": 0.39,
        "volume24hr": 452100.25,
        "volumeNum": 8900000.0,
        "liquidityNum": 612000.0,
        "slug": "btc-150k-2027",
        "endDate": "2027-01-01T00:00:00Z",
        "events": [{"id": "ev1", "slug": "btc-price-2027", "category": "Crypto"}],
    }
    row = normalize_polymarket_market(raw)
    assert row["exchange"] == "polymarket"
    assert row["yesPrice"] == 0.38
    assert row["noPrice"] == 0.62
    assert row["yesPct"] == 38.0
    assert row["spreadCents"] == 2.0
    assert row["category"] == "Crypto"
    assert row["url"] == "https://polymarket.com/event/btc-price-2027"


def test_matches_filters() -> None:
    row = {"title": "Will the Fed cut rates?", "subtitle": "25 bps", "category": "Economics", "volume24hUsd": 50000.0, "liquidityUsd": 25000.0}
    assert matches_filters(row, keywords=["fed", "bitcoin"], categories=["econ"], min_vol_24h=10000, min_liq=5000) is True
    assert matches_filters(row, keywords=["ai"], categories=[], min_vol_24h=0, min_liq=0) is False
    assert matches_filters(row, keywords=[], categories=[], min_vol_24h=100000, min_liq=0) is False
