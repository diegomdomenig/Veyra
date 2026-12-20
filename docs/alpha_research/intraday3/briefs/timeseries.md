# Lens brief: single-instrument time series, liquidity provision and market timing

- **Lens:** rules for one stock or one ETF at a time, built from its own prices, volume and trades: momentum and reversal, breakouts, volatility and volume conditions, order flow, liquidity provision, and timing the index and sector ETFs.
- **Prefix:** `TS` · **Output:** `docs/alpha_research/intraday3/ideas/timeseries.md`

## Scope

Anything that reads one instrument's own history inside the day (and over recent days) to decide when to enter and exit:

- intraday momentum and reversal: after the open, over the session, into the close, overnight against intraday;
- breakouts and failed breakouts: the opening range, the previous day's high and low, multi-day ranges, gaps that fill or extend;
- volatility and volume conditions: volatility bursts and compressions, volume surges without news, trend days and range days, realised volatility against recent days;
- order flow and trade mix: signed flow, retail flow, block trades, odd lots, off-exchange share, and what they predict for the same instrument;
- liquidity provision: fading moves that look like temporary pressure, and how to do it with limit orders or at the auctions;
- market timing with the ETFs: SPY, QQQ, IWM, DIA and the sector ETFs on their own, using their own intraday history, the time of day, the overnight move and daily conditions (VIX level, recent trend, macro days);
- technical rules with a story: moving-average and VWAP crossings, distance from the day's VWAP, support and resistance at prior levels, round numbers.

## Questions to start from (not a checklist)

- In a highly liquid ETF like SPY or QQQ, where trading costs are tiny, which intraday patterns are large and stable enough to trade a few times a day or a week?
- Which kinds of moves continue and which revert, and what tells them apart at the time: volume, news, the time of day, the market's move, the stock's volatility, how many trades made the move?
- What should a single-stock rule look like when it can enter and exit freely: entry on a condition, exit on time, on a target, on a stop or on the signal turning? Reason about which exits fit which mechanisms, and propose several to test.
- How should a rule adapt to the volatility regime, so that thresholds and holding periods mean the same thing in calm and stressed markets?
- Does the overnight move, or the move in the first 30 minutes, tell us how to trade the rest of the day?
- Can a rule on one instrument be made cheaper by trading it only at the times when spreads are tight, or by using auctions for one leg?
- What do retail flow and odd-lot activity tell us about the next minutes, hours and days of the same stock?

## Other lenses in this round

`leadlag` (cross-sectional and cross-asset information flow), `flows` (forced trading, auctions, calendar mechanics), `events` (news, earnings, filings, insiders, macro).
