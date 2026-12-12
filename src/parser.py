"""Normalizers and filters for Kalshi and Polymarket live prediction markets."""
from __future__ import annotations

import json
from typing import Any


def _num(val: Any, default: float | None = None) -> float | None:
    if val is None or val == "":
        return default
    try:
        return float(val)
    except (TypeError, ValueError):
        return default


def _clamp_prob(p: float | None) -> float | None:
    if p is None:
        return None
    if p > 1.0 and p <= 100.0:
        p = p / 100.0
    return round(max(0.0, min(1.0, p)), 4)


def normalize_kalshi_market(event: dict[str, Any], market: dict[str, Any]) -> dict[str, Any]:
    """Normalize a single Kalshi event+market payload into the unified prediction market schema."""
    ticker = str(market.get("ticker") or "")
    event_ticker = str(market.get("event_ticker") or event.get("event_ticker") or "")
    series_ticker = str(event.get("series_ticker") or "").lower()

    yes_bid = _clamp_prob(_num(market.get("yes_bid_dollars")) if market.get("yes_bid_dollars") is not None else _num(market.get("yes_bid")))
    yes_ask = _clamp_prob(_num(market.get("yes_ask_dollars")) if market.get("yes_ask_dollars") is not None else _num(market.get("yes_ask")))
    last_p = _clamp_prob(_num(market.get("last_price_dollars")) if market.get("last_price_dollars") is not None else _num(market.get("last_price")))

    if yes_bid is not None and yes_ask is not None and yes_ask > 0:
        yes_price = round((yes_bid + yes_ask) / 2.0, 4)
        spread_cents = round(max(0.0, (yes_ask - yes_bid) * 100.0), 2)
    else:
        yes_price = last_p if last_p is not None else yes_ask
        spread_cents = None

    no_price = round(1.0 - yes_price, 4) if yes_price is not None else None
    yes_pct = round(yes_price * 100.0, 2) if yes_price is not None else None

    vol24 = _num(market.get("volume_24h_fp"))
    if vol24 is None:
        vol24 = _num(market.get("volume_24h"), 0.0) or 0.0
    total_vol = _num(market.get("volume_fp"))
    if total_vol is None:
        total_vol = _num(market.get("volume"), 0.0) or 0.0
    open_int = _num(market.get("open_interest_fp"))
    if open_int is None:
        open_int = _num(market.get("open_interest"), 0.0) or 0.0
    liq = _num(market.get("liquidity_dollars"))
    if liq is None:
        liq = _num(market.get("liquidity"), open_int) or open_int

    title = str(market.get("title") or event.get("title") or ticker).strip()
    subtitle = str(market.get("yes_sub_title") or market.get("subtitle") or event.get("sub_title") or "").strip() or None
    category = str(event.get("category") or market.get("category") or "").strip() or None
    url = f"https://kalshi.com/markets/{series_ticker}/{event_ticker.lower()}" if series_ticker and event_ticker else f"https://kalshi.com/markets/{ticker.lower()}"

    return {
        "exchange": "kalshi",
        "marketId": ticker,
        "eventTicker": event_ticker or None,
        "title": title,
        "subtitle": subtitle,
        "category": category,
        "yesPrice": yes_price,
        "noPrice": no_price,
        "yesPct": yes_pct,
        "yesBid": yes_bid,
        "yesAsk": yes_ask,
        "spreadCents": spread_cents,
        "volume24hUsd": round(vol24, 2),
        "totalVolumeUsd": round(total_vol, 2),
        "liquidityUsd": round(liq, 2),
        "openInterest": round(open_int, 2),
        "closeTime": market.get("close_time") or market.get("expected_expiration_time"),
        "url": url,
    }


def normalize_polymarket_market(raw: dict[str, Any]) -> dict[str, Any]:
    """Normalize a single Polymarket Gamma API market into the unified schema."""
    prices_raw = raw.get("outcomePrices")
    if isinstance(prices_raw, str):
        try:
            prices_list = json.loads(prices_raw)
        except ValueError:
            prices_list = []
    elif isinstance(prices_raw, list):
        prices_list = prices_raw
    else:
        prices_list = []

    outcomes_raw = raw.get("outcomes")
    if isinstance(outcomes_raw, str):
        try:
            outcomes = json.loads(outcomes_raw)
        except ValueError:
            outcomes = []
    elif isinstance(outcomes_raw, list):
        outcomes = outcomes_raw
    else:
        outcomes = []

    yes_price = _clamp_prob(_num(prices_list[0])) if len(prices_list) >= 1 else None
    no_price = _clamp_prob(_num(prices_list[1])) if len(prices_list) >= 2 else (round(1.0 - yes_price, 4) if yes_price is not None else None)
    yes_pct = round(yes_price * 100.0, 2) if yes_price is not None else None

    best_bid = _clamp_prob(_num(raw.get("bestBid")))
    best_ask = _clamp_prob(_num(raw.get("bestAsk")))
    spread_cents = round(max(0.0, (best_ask - best_bid) * 100.0), 2) if (best_bid is not None and best_ask is not None) else None

    vol24 = _num(raw.get("volume24hr"), 0.0) or 0.0
    total_vol = _num(raw.get("volumeNum"))
    if total_vol is None:
        total_vol = _num(raw.get("volume"), 0.0) or 0.0
    liq = _num(raw.get("liquidityNum"))
    if liq is None:
        liq = _num(raw.get("liquidity"), 0.0) or 0.0

    events = raw.get("events") or []
    parent = events[0] if events and isinstance(events[0], dict) else {}
    category = str(raw.get("category") or parent.get("category") or "").strip() or None
    slug = str(raw.get("slug") or "")
    event_slug = str(parent.get("slug") or slug)
    url = f"https://polymarket.com/event/{event_slug}" if event_slug else "https://polymarket.com"

    subtitle = str(raw.get("groupItemTitle") or (outcomes[0] if outcomes and str(outcomes[0]).lower() != "yes" else "") or "").strip() or None

    return {
        "exchange": "polymarket",
        "marketId": str(raw.get("id") or ""),
        "eventTicker": str(parent.get("id") or "") or None,
        "title": str(raw.get("question") or "").strip(),
        "subtitle": subtitle,
        "category": category,
        "yesPrice": yes_price,
        "noPrice": no_price,
        "yesPct": yes_pct,
        "yesBid": best_bid,
        "yesAsk": best_ask,
        "spreadCents": spread_cents,
        "volume24hUsd": round(vol24, 2),
        "totalVolumeUsd": round(total_vol, 2),
        "liquidityUsd": round(liq, 2),
        "openInterest": None,
        "closeTime": raw.get("endDate") or raw.get("endDateIso"),
        "url": url,
    }


def matches_filters(
    row: dict[str, Any],
    *,
    keywords: list[str],
    categories: list[str],
    min_vol_24h: float,
    min_liq: float,
) -> bool:
    if (row.get("volume24hUsd") or 0.0) < min_vol_24h:
        return False
    if (row.get("liquidityUsd") or 0.0) < min_liq:
        return False
    if keywords:
        hay = f"{row.get('title') or ''} {row.get('subtitle') or ''} {row.get('category') or ''}".lower()
        if not any(kw.lower() in hay for kw in keywords):
            return False
    if categories:
        cat_hay = f"{row.get('category') or ''} {row.get('title') or ''}".lower()
        if not any(c.lower() in cat_hay for c in categories):
            return False
    return True
