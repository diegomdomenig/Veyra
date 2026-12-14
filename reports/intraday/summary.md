# Intraday round: summary and finalist shortlist (2026-12-13)

**Scope:** in-sample 2012-2019 only. Nothing has been run on 2020-21 or later.
- **Selection rule:** candidates are kept on **gross** edge. Net is shown with the cost gap and the levers that could close it. No candidate is dropped because costs currently eat it.
- **Sources:** six agent families (auction, news, liq, eod, leadlag, ix) and the Jev news run. Full detail is in `reports/intraday/{family}.md` and `reports/intraday/jev_news.md`.
- **Costs:** the bar-based `CostModel` at $25k a trade: spread, square-root impact, fees and the hedge.
- **Prices:** every VWAP-priced number uses the cleaned 5-minute bars (v2, see "Data fixes").

## Event candidates, ranked by gross bp per trade

| # | candidate | family | trades/day | gross bp (t) | net bp | yrs + | trend | main lever |
|---|---|---|---|---|---|---|---|---|
| 1 | Overextension fade in volatile names (C2, σ ≥ 1.8%), to close | liq | 2.4 | **34.1** (6.3) | +25.3 | 8/8 | weaker 2018-19 (8.8, 16.5) | already net-positive |
| 2 | **Earnings open book**, to next close (to the same close: 21.9 / 13.7) | news | 5.3 | **28.1** (4.0) | +19.9 | 8/8 | decays: 25 → 12 bp by 2019 | spreads on earnings mornings are about 2× the model: check with quotes |
| 3 | **Jev agrees with overnight gap > 2σ** (J-B), 09:35 to 15:35 | Jev | 2.1 | **25.9** (4.6) | +13.0 | 7/8 | **2019 −10** | shorts only (85% of gross); a 3σ gap gives 39.7 / 26.6 |
| 4 | **Earnings pre-market gap follow, \|z\| > 4**, opening auction (MOO) to closing auction (MOC) | auction | 4.2 | **23.8** (3.8) | +21.2 | 8/8 | stable | uses auction prints, so cost is only 2.6 bp; probably overlaps #2 |
| 5 | No-news gap fade ≥ 3σ (C3), 09:35 to close | liq | 7.3 | 19.0 (3.0) | +9.6 | 7/8 | 2016 −1.5, 2019 7.8 | |
| 6 | **Overextension fade (C1)**, to close | liq | 7.5 | 17.4 (6.9) | +11.0 | 8/8 | **about 0 net in 2018-19** | cap of 10 a day: 14.9 / 8.3; C2 is the stronger subset |
| 7 | Novel-news gap follow (C) | news | 1.6 | 16.8 (3.8) | +7.7 | 7/8 | | overlaps J-B; Jev's direction filter may be the better version |
| 8 | Earnings 2-4σ gap fade, 10:00 (B) | news | 2.7 | 14.9 (3.7) | +9.4 | 7/8 | | |
| 9 | Jev overnight articles at 09:35, conf ≥ 0.8, not earnings (J-A), one per name-day | Jev | 13.1 | 11.9 (**7.8**) | −0.7 | 8/8 | 2019 about 1 bp | gap filter (→ #3); later entry; shorts |
| 10 | **Jev intraday, your design** (J-C): entry 1 min after publication, 3-min VWAP, 60-min hold, conf ≥ 0.8 | Jev | 4.5 | 9.1 (6.7) | −0.6 | **8/8** | 2019 4.9 | longer hold; shorts (11.0); real spreads |
| 11 | Stock lags an ETF shock, 10:00-11:30, to close (J4) | leadlag | 11.3 | 8.8 (4.3) | +2.8 | 8/8 | 2019 1.9 | 42% of P&L on 61 shock days: trade only those |
| 12 | Auction **composite**, 1% tails (MOC to MOO, then MOO to MOC). *2026-12-13: re-run with the overnight decision before NYSE's MOC cut-off (15:40 before April 2019): 8.6 → 8.4 gross, net 6.6 → 6.4* | auction | 38 | 8.4 (**8.1**) | +6.4 | 8/8 | stable | capacity, not cost: the opening auction is the bottleneck |
| 13 | Opening-auction seasonality | eod | 10.7 | 8.0 (7.5) | +1.6 | 8/8 | stable | top 600: 7.2 / +2.0 |
| 14 | Earnings-peer catch-up, to next close (J11) | leadlag | 13.7 | 9.7 (2.5) | 0.0 | 8/8 | **decays to about 0 by 2019** | |
| 15 | **Overnight/intraday tug of war**, 1% tails | auction | 40 | 7.2 (6.6) | +5.2 | 8/8 | stable | ~ #12 without the extras (#12 was assembled after the screen) |
| 16 | Big-day SPY intraday momentum | eod | 0.16 | 6.3 (3.9) | +4.7 | 7/8 | | one ETF trade, about 40 a year; cheap to run |
| 17 | **Close seasonality** (`cs_full`) | eod | 6.1 | 5.7 (**15.0**) | +0.2 | 8/8 | very stable (3.5-8.1) | the highest t of the round. Top 600: +0.7 net. Execution at the auctions or patient limit orders |
| 18 | No-news jump fade, 30 min (calibration) | calib. | 59 | 2.3 (9.5) | −3.8 | | | only as a feature or filter |

Separately, the **ix family** produced 28 daily alphas from intraday and tick data, run through the daily harness:
- The equal-risk set has gross h0 Sharpe **4.18**: 3.40 for the 15:30-safe subset, with correlation 0.33 to the library.
- Adding it to the 40-alpha library lifts the library's equal-risk gross h0 from 2.02 to 3.46.
- Best alphas:
  - retail order-flow imbalance, 5-day (1.72, fading by 2018-19);
  - range shock (1.67);
  - TRF share jump (1.19);
  - realised kurtosis (0.89, net +0.30).
- The agent recommends 13 for the combiner; the list is in `reports/intraday/ix.md`.

## Patterns across the round

1. **Earnings and news gaps keep going rather than reversing.** This shows up in #2, #3, #4, #7 and #9. The earnings gap is priced at the open (Jev's earnings calls are worth about 0 after 09:30). The non-earnings news gap (analyst actions, guidance) keeps drifting all day.
2. **Moves without news reverse.** This shows up in #1, #5, #6 and #18. Liquidity shocks with no news fade, and fade most in volatile names.
3. **Many candidates fade in 2018-19:** #2, #3, #6, #11, #14 and the retail-imbalance ix alpha. The 2020-21 check is what tells real decay from a weak stretch, which is the case for picking finalists by family, not by single number.
4. **Auctions are the cheap place to trade.** Auction candidates (#4, #12, #15) pay about 2 bp per round trip, against 8-13 bp for VWAP entries at the open. Most of the gap between gross and net in this table is the cost of entering in continuous trading near the open.

## Finalist shortlist for the 2020-21 pseudo-holdout (your pick)

Each candidate gets **one** run on 2020-21 with its in-sample parameters frozen. That uses up the pseudo-holdout for that candidate, so these are proposals for you to edit.

- **Proposed (10):**
  - #1 C2 and #6 C1 (one family, two thresholds)
  - #2 earnings open book
  - #3 Jev J-B
  - #4 earnings pre-market gap follow (auction)
  - #10 Jev J-C (your design)
  - #11 J4
  - #12 auction composite, with #15 tug of war as its plain version
  - #16 SPY momentum
  - #17 close seasonality
- **Optional (5):** #5 C3, #7 news C, #8 news B, #13 opening-auction seasonality, #9 Jev J-A
- **Not proposed:** #14 J11 (already decayed to about 0 in-sample) and #18 (a feature, not a strategy)
- **ix daily alphas:** run the agent's 13 recommended alphas through the existing daily holdout path, as one set

Jev scores for 2020-21 are **already computed** (the full run covered 2012-2021), so the Jev finalists need no new OpenRouter spend. The key has $18.72 left.

## Data fixes made tonight (all in-sample infrastructure)

1. **Massive minute VWAPs are sometimes wrong.**
   - 0.4-10% of 1-minute bars (2-4% for SPY) have a `vwap` outside [low, high].
   - New `bars.minute_price()` falls back to (H+L+C)/3 for those bars.
   - `bars5` is rebuilt as VERSION 2 for 2011-2021, and the minute backtester uses the same price.
   - The news and liq leads were re-run: the earnings open book is unchanged; C1 went from 18.9 to 17.4 gross.
2. **The calibration "no-news" filter looked ahead.** It used news published later the same day. Fixed in `calibrate.py`; `reports/intraday_calibration.md` was re-rendered with an updated reading.
3. **One company-alias batch was corrupted** by parallel agents sharing scratch files. It was redone and verified before the Jev run.

## Costs checked against real quotes

The quote agent sampled NBBO quotes on 120 sessions, one a month in 2012-2021: 261 GB streamed, nothing raw kept. Report: `reports/intraday_spreads.md`.

**What it found about the bar spread estimate:**
- It is about right for the median name, but about **21% too low on average cost** (2020-21: 32%).
- Most of the error comes from price: it is 5-14% too high under $20 and 42-51% too low above $100.
- It is also too low by 23-34% from 10:00 to 12:00.
- A log-linear correction fitted on 2012-2019 gets within 5% of average cost on 2020-21.

**What I changed:** the correction is in `costs.py` as `CostModel(spread_model="quote")`, with ETFs at their measured spreads (SPY 0.26 bp). It is used by `events`, `minute_events`, `news.backtest` and `leadlag.run_many`, and it is **opt-in**: the default is still the bar estimate.

**Re-costing the shortlist with it** changes little (gross is unchanged; cost per trade in bp, bar → quote):

| candidate | gross | cost (bar → quote) | net (bar → quote) |
|---|---|---|---|
| #2 earnings open book, to close | 21.8 | 8.2 → 9.0 | 13.7 → 12.8 |
| #2 same, to next close | 28.1 | 8.2 → 9.0 | 19.9 → 19.1 |
| #1 liq C2 | 34.1 | 8.8 → 9.1 | 25.3 → 25.0 |
| #6 liq C1 | 17.4 | 6.5 → 6.9 | 11.0 → 10.6 |
| #5 liq C3 | 19.0 | 9.4 → 9.2 | 9.6 → 9.8 |
| #3 Jev J-B | 25.9 | 12.9 → 12.6 | 13.0 → 13.3 |
| #9 Jev J-A | 11.9 | 12.5 → 12.0 | −0.7 → −0.1 |
| #10 Jev J-C | 9.1 | 9.7 → 10.3 | −0.6 → −1.2 |
| #11 leadlag J4 | 8.9 | 5.9 → 7.7 | 2.9 → 1.2 |
| #17 close seasonality | 5.7 | 5.5 → 5.7 | 0.2 → 0.0 |

**What the re-costing shows:**
- Mid-morning entries (J4) take the biggest hit.
- Entries at the open and at 15:30 barely move: the open is not much worse than the model had it, and the last half hour is cheaper than the model.
- Auction candidates pay `auction_bps` and are unaffected. Their 1 bp per side has not been checked against data.
- The quote data shows effective spreads are about 0.7-0.8 of quoted spreads, so passive execution is a real lever for #17 and #13.

## Needs your decision

1. **Finalists** (above).
2. **Daily library look-ahead: FIXED 2026-12-13** (panel cache v5; `rev_close_vwap` gross 4.71 -> 1.29, `rev_vwap_5d` -0.60 -> 0.61, `pca_s_vwap` -0.15 -> 0.86; combiner re-run). Original note:
   - `panel.vwap` comes from Massive's daily bars and **includes after-hours trades**, so the alphas built on it look ahead when traded at the close.
   - On a regular-session VWAP, `rev_close_vwap` gross h0 falls from 4.71 to 1.29. `rev_vwap_5d` and `pca_s_vwap` (through `r_vwap`) are affected too.
   - Fix: rebuild `panel.vwap` from the trade summary's regular-session VWAP, then re-run the library evals and the combiner.
   - Not done overnight, because the daily track is paused.
3. **Shared-module requests from the agents**:
   - in the event backtester (`events.py`): opening-auction entry, a hedge ETF chosen per trade, several exits per trade, and re-summarising a subset (now in `minute_events.subset`);
   - a spread uplift on event days;
   - a trading-calendar helper;
   - UTF-8 stdout on Windows.
4. **Default cost model.**
   - Should the quote-calibrated spread become the default (see the section above)? It is opt-in for now, so logged runs stay comparable.
   - The fit is in `reports/intraday_spreads.md`; it used NBBO quotes from 2020-21 to check the cost model, which spends spreads only, not alpha returns.
5. **Commit.** Nothing from this round is committed yet: the agents' code and tests, the Jev pipeline, the minute backtester and the reports.
