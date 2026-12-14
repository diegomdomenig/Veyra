# Intraday round 2: merged idea shortlist (2026-12-13)

**Sources:** two Fable 5.2 idea lists.
- `ideas_round2_mechanics.md` (M1-M31): market mechanics and order flow.
- `ideas_round2_information.md` (I1-I35): information and events.

**Merging.** Duplicates are merged and ideas are grouped into batches that share code, one Opus agent per batch. Within a batch, ideas are ordered by the agents' expected value × probability and my own read. Every number is a prior, not a result. All tests are in-sample 2012-2019 only.

## Batches, in suggested order

### 1. Auction-order engineering: trade the close and open with conditional orders (M1-M4)
- **M1 LOC ladder.** Limit-on-close orders that fill only when the closing print overshoots, exiting at the next open. In-house evidence: the closing-print overshoot reverses 7 bp at t 10, but until now it was untradable because the print is the signal.
- **M2 LOO ladder.** The same at the opening auction for no-news names, plus an expiry-Friday variant.
- **M3 Imbalance-publication footprint.** The tape jump in the minute the exchange publishes the closing imbalance gives the imbalance sign without NOII data.
- **M4 Delayed NYSE opens.** A late opening print marks an imbalance-driven gap; fade it.
- **Why first:** cheapest venue (about 2 bp a round trip), auction-scale capacity, no new data.

### 2. Make the working edges cheaper and sharper (I1, I3, I4, I5+M5, M6, M31, slices I17 and I27)
- **I1 Jev-confirmed gap at the opening auction** instead of 09:35. Same gross (about 26 bp); cost falls from about 13 to about 2.6 bp.
- **I3 Fresh against confirmed.** Split Jev intraday news by the move before publication.
- **I4 + M31 Overextension fades:** Jev-defined "no news", a news stop, and gating by recent capital state.
- **I5 + M5 Gap anatomy.** Where overnight the gap was made, and how much the opening auction participated: liquidity gaps fade, information gaps continue.
- **M6 Retail-attention MOO fade.** Short attention-driven pre-market pops at the open.
- **I17 / I27 slices of I1's trade log:** distraction (busy mornings) and pre-positioning (run-up, short volume, retail flow).

### 3. EDGAR as the primary wire (I6-I8, I10-I15+M20; extends the running 8-K test)
- **I6 Overnight 8-Ks scored at source,** about 61k (most have no article), traded MOO→MOC. About $3 of Jev.
- **I7 Burial score** (timing and content of late-evening filings), **I8 typed 8-K events with fixed signs**, **I10 late-filing notices**.
- **I11 Insider purchases** at Form 4 acceptance. **I12 Activist ladder** (13D, 13G to 13D switches, Item 4 escalations).
- **I13 + M20 Overnight equity offerings** (day-one support against "news gaps continue"), **I14 convertible hedging**, **I15 stock-deal acquirers**.
- **Constraints:** one EDGAR downloader at a time, because of the SEC rate limit. Jev spend about $5-8 of the $17-18 left.

### 4. Forced flows on known dates (M7-M15, M21)
- **M7 S&P quarterly share true-up,** signed from buybacks and issuance. A first stage against closing-auction share gates any return test.
- **M8 SPLV/SPHB reconstitution** (replicated rankings). **M9 index additions and deletions, and Russell day**, at the auctions.
- **M10 leveraged sector-ETF rebalance,** **M11 vol-control clock,** **M12 signed month-end rebalance.**
- **M13 dividend pay-date reinvestment,** **M14 SPY overnight inventory drift,** **M15 quarter-end marking,** **M21 expiry pin.**
- **Note:** each is small or lumpy on its own; together they feed the closing-flow forecaster (moonshot M-1).

### 5. Earnings and analysts (I16+M30, I19, I20, I18)
- **I16 + M30 Earnings path:** the headline window against the call window against pre-market, using extended-hours bars, at the auctions.
- **I19 Analyst echo:** predictable downgrades after a bad day, against unprompted ones. This would explain why analyst gaps continue in J-B but reverse in the news family.
- **I20 Price-target innovation and broker skill;** **I18 typed read-through to peers** (Jev labels the driver).

### 6. Execution for the daily book (M27-M29, M26)
- **M27 Auction-leg atlas:** every library, ix and rx alpha in its overnight and intraday leg at the auctions. Split-half selection.
- **M28 Auction router:** choose MOC, VWAP, LOC or next MOO for each daily-book order.
- **M29 Passive entry with trade-through fills:** could rescue close seasonality (t 15, net 0).
- **M26 TRF jump decomposition.**
- **Needs first:** the `panel.vwap` after-hours fix, or exclude those alphas.

### 7. Regulatory kinks and scheduled releases (M16, M17+I31, M18, M19, M22+I29)
- **M16 Rule 201:** short-sale restriction discontinuity at −10%.
- **M17 + I31 Halts and volatility pauses:** fade without news, follow with news.
- **M18 Reg SHO close-out clock.**
- **M19 Buyback safe-harbour clock.**
- **M22 + I29 Scheduled-release laggards:** start by splitting J4's P&L by release times.

### Later, lower prior or heavier
- **Attention and media:** I22 media-pick pop fade, I23 celebrity 13F pop fade, I24 Wikipedia attention spike, I25 movers-list fade.
- **Text and channels:** I26 rumour grading, I32 short-seller reports, I33 options alerts.
- **Relationships and relative value:** I34 customer shock to suppliers, M23 sibling-ETF dislocations, M24 beta compression, M25 twin share classes.
- **Other:** I2 the last-hour news hole, I21 co-coverage spillover, I35 alt-data event sweep, I9 diff reader (L effort).

### Moonshots
- **Closing-flow forecaster:** combines the batch 1 and batch 4 signals.
- **Trade after hours** on earnings and 8-Ks, exiting at the next opening auction.
- **Tape forensics:** re-stream the trade files for intermarket-sweep, QCT and midpoint prints.
- **Quant-deleveraging detector.**
- **Targeted NBBO quotes** with a queue-aware fill model, to reopen the 30-60 minute holds.
- **Nowcast "news is coming"** from the tape.
- **SEC comment letters;** **monthly-metric 8-Ks.**

## Shared infrastructure the batches need (build once)
- **Auction exits in `minute_events`:** close and next open.
- **A helper** that turns an overnight event table into MOO→MOC trades (the auction evaluator).
- **A limit-order fill model** for LOC/LOO at the auctions and for passive fills on minute bars.
- **A trading-calendar helper:** index event dates, third Fridays, month and quarter ends.
