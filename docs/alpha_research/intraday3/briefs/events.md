# Lens brief: information arrival and events

- **Lens:** how prices react, within the day and after it, to timestamped information: news, earnings, filings, insider trades, analyst actions and macro releases.
- **Prefix:** `EV` · **Output:** `docs/alpha_research/intraday3/ideas/events.md`

## Scope

Anything triggered by a piece of information whose public time we know:

- news articles: by topic, novelty, number of tickers, time of day, language, whether the price had already moved, repeated or follow-up stories, news bursts;
- earnings: releases before the open, during the session and after the close; the opening reaction, the first hour, the rest of the day, the next days; surprise measures that are point in time;
- SEC filings accepted during the session or before the open: 8-K items (guidance, executive departures, agreements, auditor changes, other events), offerings (S-3, 424B), activist and ownership filings (13D/G), late-filing notices;
- insider trades (Form 4) public during the session or overnight;
- analyst actions: upgrades, downgrades, initiations, price-target changes, by broker, time and price context;
- macro releases (08:30, 10:00, 14:00 FOMC) and how stocks, sectors and the ETFs digest them;
- text read by a language model (direction, materiality, novelty, topic), where you can say what the model should be asked.

## Questions to start from (not a checklist)

- The owner's example: news comes out during the day and we buy at once. What holding period does the mechanism imply: a fast move over minutes, a drift to the close, a continuation over days? Propose several and say which you expect.
- How do we tell, at the time, whether an event is already priced: the move before the timestamp, volume, the spread, whether it is the first story of the day?
- Benzinga is editorial and can lag the original release. How can a thesis be built that is robust to a late timestamp (entering only after the move is confirmed, trading the second-day reaction, trading peers instead)?
- Which events are under-reacted to (complex, unusual, released at odd times, about small or neglected firms) and which over-reacted to (vivid, widely covered, retail-heavy)?
- Do events cluster by time (Friday evenings, pre-market, during lunch), and does time of release change the reaction?
- What happens to a stock's peers, suppliers, customers and sector ETF when it has an event?
- What about the absence of news: big moves without any story, or a scheduled event that brings no surprise?
- Can insider purchases or sales filed during the session be traded at once, and does the filer's role, size or history matter?

## Other lenses in this round

`leadlag` (cross-sectional and cross-asset information flow), `flows` (forced trading, auctions, calendar mechanics), `timeseries` (single-stock and ETF time-series rules, momentum and reversal, liquidity provision, market timing).
