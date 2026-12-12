"""Apify Actor entry point for Kalshi & Polymarket Unified Prediction Markets API."""
from __future__ import annotations

import asyncio
from typing import Any

import httpx
from apify import Actor

from .parser import matches_filters, normalize_kalshi_market, normalize_polymarket_market

KALSHI_EVENTS_URL = "https://api.elections.kalshi.com/trade-api/v2/events"
POLY_MARKETS_URL = "https://gamma-api.polymarket.com/markets"
HEADERS = {
    "User-Agent": "PredictionMarketsAPI/1.0 (+https://apify.com/vimplement)",
    "Accept": "application/json",
}


async def _fetch_kalshi(
    client: httpx.AsyncClient,
    *,
    max_items: int,
    keywords: list[str],
    categories: list[str],
    min_vol_24h: float,
    min_liq: float,
) -> list[dict[str, Any]]:
    collected: list[dict[str, Any]] = []
    cursor: str | None = None
    max_pages = 8 if (keywords or categories or min_vol_24h > 0) else 3
    for _ in range(max_pages):
        params: dict[str, Any] = {"status": "open", "with_nested_markets": "true", "limit": 100}
        if cursor:
            params["cursor"] = cursor
        try:
            r = await client.get(KALSHI_EVENTS_URL, params=params, timeout=18.0)
            r.raise_for_status()
            payload = r.json()
        except Exception as exc:
            Actor.log.warning(f"Kalshi fetch error: {exc}")
            break
        events = payload.get("events") or []
        if not events:
            break
        for ev in events:
            for m in (ev.get("markets") or []):
                if m.get("status") not in (None, "active", "open"):
                    continue
                row = normalize_kalshi_market(ev, m)
                if matches_filters(row, keywords=keywords, categories=categories, min_vol_24h=min_vol_24h, min_liq=min_liq):
                    collected.append(row)
        cursor = payload.get("cursor")
        if not cursor or len(collected) >= max_items * 3:
            break
    return collected


async def _fetch_polymarket(
    client: httpx.AsyncClient,
    *,
    max_items: int,
    keywords: list[str],
    categories: list[str],
    min_vol_24h: float,
    min_liq: float,
) -> list[dict[str, Any]]:
    collected: list[dict[str, Any]] = []
    max_pages = 8 if (keywords or categories) else 3
    for page in range(max_pages):
        params: dict[str, Any] = {
            "active": "true",
            "closed": "false",
            "order": "volume24hr",
            "ascending": "false",
            "limit": 100,
            "offset": page * 100,
        }
        try:
            r = await client.get(POLY_MARKETS_URL, params=params, timeout=18.0)
            r.raise_for_status()
            batch = r.json()
        except Exception as exc:
            Actor.log.warning(f"Polymarket fetch error: {exc}")
            break
        if not isinstance(batch, list) or not batch:
            break
        for raw in batch:
            row = normalize_polymarket_market(raw)
            if matches_filters(row, keywords=keywords, categories=categories, min_vol_24h=min_vol_24h, min_liq=min_liq):
                collected.append(row)
        if len(batch) < 100 or len(collected) >= max_items * 2:
            break
    return collected


def _sort_rows(rows: list[dict[str, Any]], sort_by: str) -> list[dict[str, Any]]:
    if sort_by == "totalVolume":
        return sorted(rows, key=lambda r: -(r.get("totalVolumeUsd") or 0.0))
    if sort_by == "liquidity":
        return sorted(rows, key=lambda r: -(r.get("liquidityUsd") or 0.0))
    if sort_by == "closeTime":
        return sorted(rows, key=lambda r: str(r.get("closeTime") or "9999"))
    return sorted(rows, key=lambda r: -(r.get("volume24hUsd") or 0.0))


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        exchanges = [str(e).strip().lower() for e in (inp.get("exchanges") or ["kalshi", "polymarket"]) if str(e).strip()]
        keywords = [str(k).strip() for k in (inp.get("keywords") or []) if str(k).strip()]
        categories = [str(c).strip() for c in (inp.get("categories") or []) if str(c).strip()]
        min_vol_24h = max(0.0, float(inp.get("minVolume24hUsd", 0) or 0))
        min_liq = max(0.0, float(inp.get("minLiquidityUsd", 0) or 0))
        max_per_ex = max(1, min(500, int(inp.get("maxMarketsPerExchange", 50))))
        sort_by = str(inp.get("sortBy") or "volume24h")

        async with httpx.AsyncClient(headers=HEADERS, timeout=20.0) as client:
            tasks = []
            if "kalshi" in exchanges:
                tasks.append(_fetch_kalshi(client, max_items=max_per_ex, keywords=keywords, categories=categories, min_vol_24h=min_vol_24h, min_liq=min_liq))
            if "polymarket" in exchanges:
                tasks.append(_fetch_polymarket(client, max_items=max_per_ex, keywords=keywords, categories=categories, min_vol_24h=min_vol_24h, min_liq=min_liq))

            results = await asyncio.gather(*tasks)

        final_rows: list[dict[str, Any]] = []
        counts = {"kalshi": 0, "polymarket": 0}
        for batch in results:
            ranked = _sort_rows(batch, sort_by)[:max_per_ex]
            for r in ranked:
                counts[r["exchange"]] = counts.get(r["exchange"], 0) + 1
                final_rows.append(r)

        final_rows = _sort_rows(final_rows, sort_by)
        if final_rows:
            await Actor.push_data(final_rows)
            try:
                await Actor.charge(event_name="market-extracted", count=len(final_rows))
            except Exception:
                pass

        await Actor.set_value("OUTPUT", {
            "total": len(final_rows),
            "ok": len(final_rows),
            "kalshi": counts.get("kalshi", 0),
            "polymarket": counts.get("polymarket", 0),
        })
