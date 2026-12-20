# Lens brief: cross-sectional and cross-asset information flow

- **Lens:** how information and price moves spread across stocks, sizes, sectors and instruments during the day, and cross-sectional relative value.
- **Prefix:** `LL` · **Output:** `docs/alpha_research/intraday3/ideas/leadlag.md`

## Scope

Anything where one instrument's move, or a group's move, tells us about another's next move, or where a stock's price is out of line with its group's at a moment in the day:

- leaders and followers: large to small caps, ETFs to members, members to ETFs, the first movers in a sector to the rest;
- linked firms: customers and suppliers, competitors, news co-mentions, common owners, firms with correlated histories;
- relative value inside the day: a stock against its industry, its sector ETF, its peers or its own beta-implied move; intraday pairs and baskets;
- dispersion and correlation: days or hours when stocks move together or apart, and what follows;
- cross-asset: rates (TLT), credit (HYG, LQD), oil (USO, XLE, XOP), gold (GDX, GLD), banks and regional banks (KBE, KRE) and their links to stocks;
- cross-sectional rankings computed at chosen times of the day, with z-scores against industry, sector or peer groups.

## Questions to start from (not a checklist)

- The owner's own example: when a large company moves sharply, do smaller companies in its sector follow with a delay, and does the delay depend on size, attention, liquidity or news?
- Which direction does information flow: from the ETF to its members, or from a few heavy members to the ETF and then to the rest?
- How fast is the catch-up: seconds, minutes, hours, overnight? Does it differ by time of day or market regime?
- When a stock's move is not explained by its sector or the market, is the residual information (to follow) or noise (to fade)? What tells the two apart: news, volume, size, the spread, the time of day?
- Can a firm-specific event (earnings, a filing, a downgrade) at one firm be traded through its peers, customers or suppliers inside the same session?
- How should groups be defined for intraday use: industry codes, ETF membership, return correlations over recent days or minutes, text links? Do faster-updating groups beat static ones?
- What does the cross-section of intraday returns look like at 10:00, 12:00, 15:00, and which ranking at which time predicts the rest of the day or the next day?
- Are there lead-lag links between the ETFs themselves (sectors leading the index, small caps lagging large caps, credit leading equities)?

## Other lenses in this round

`flows` (forced trading, auctions, calendar mechanics), `events` (news, earnings, filings, insiders, macro), `timeseries` (single-stock and ETF time-series rules, momentum and reversal, liquidity provision, market timing).
