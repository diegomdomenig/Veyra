# Lens brief: flows, market mechanics and the trading calendar

- **Lens:** trading that is forced, scheduled or mechanical, and the market's own structure: auctions, index and fund flows, hedging, the clock and the calendar.
- **Prefix:** `FL` · **Output:** `docs/alpha_research/intraday3/ideas/flows.md`

## Scope

Anything where someone has to trade at a predictable time, size or direction, or where the market's rules shape prices:

- the opening and closing auctions: imbalances implied by the day so far, auction volume, auction prices against continuous trading, overnight against intraday;
- index events: S&P 500 adds and deletes, Russell reconstitution, MSCI rebalances, quarterly index weight changes;
- fund and ETF flows: end-of-day ETF rebalancing, leveraged and inverse ETF rebalancing into the close, flows at month and quarter ends, window dressing, pension and target-date rebalancing after big moves;
- hedging flows: option expiry days, quarterly expiries, gamma-type effects that can be proxied without options data (pinning near round strikes, behaviour on expiry days), index futures rolls;
- execution footprints: VWAP and TWAP algorithms, large orders worked over a day, time-of-day volume patterns;
- the clock: the first minutes after the open, lunch, the last half hour, early closes, Mondays and Fridays, days around holidays, dividend ex-dates and pay dates;
- market rules: the short-sale price test (Rule 201), the Reg SHO threshold list, tick sizes and price levels, halts and limit up/limit down (proxied from the bars).

## Questions to start from (not a checklist)

- Who must trade into the close, and can we predict their direction from what happened before 15:30 (the day's move, the ETFs' moves, the stock's index memberships)?
- How do opening-auction prices relate to the overnight news and to the first hour? Is the open systematically too high or too low anywhere?
- What does a forced seller's footprint look like in the bars and trade features (persistent signed flow, volume at fixed times), and how long does the pressure last before it reverses?
- Which calendar days change intraday dynamics (expiries, month-end, index events, FOMC days), and can existing rules be switched on or off by them?
- Leveraged and inverse ETFs must buy after up days and sell after down days near the close: which stocks and sectors are most exposed, and when is the pressure big relative to volume?
- Do round numbers, previous highs and lows, or the previous close act as magnets or barriers inside the day?
- Where is liquidity paid for most: which times, names and situations reward someone who supplies it, and how could we do that with limit orders or auctions?

## Other lenses in this round

`leadlag` (cross-sectional and cross-asset information flow), `events` (news, earnings, filings, insiders, macro), `timeseries` (single-stock and ETF time-series rules, momentum and reversal, liquidity provision, market timing).
