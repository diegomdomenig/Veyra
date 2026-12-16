# Cluster brief: short selling

*For the ideation agent covering **short selling**: FINRA daily short-sale volume, FINRA short interest, FINRA weekly ATS volume and SEC fails-to-deliver. Read the shared instructions and the data card first. Your output goes to `docs/alpha_research/ideas/short_selling.md` with ID prefix `SH`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| SH | Short selling: daily short volume, short interest, ATS volume, fails-to-deliver | `docs/alpha_research/ideas/short_selling.md` | `SH` |

## What this data is good for

Short sellers are, on average, informed and patient, and shorting is costly and constrained. This data shows short selling at three speeds:

- **daily flow:** off-exchange short-sale volume, every session from 2009. It is the only source here that covers the whole research window at daily frequency, so it should carry most fast ideas. But it is noisy: much of it is market makers shorting to fill retail buys.
- **positions:** short interest, twice a month with a 10-14 day delay, from 2018 only. It is slower and cleaner, but its history is short.
- **settlement stress:** fails-to-deliver, published per half-month 2-6 weeks late, and threshold lists. With no borrow-fee data, fails are our best sign that a stock is hard to borrow.

Weekly ATS volume adds where off-exchange volume trades (dark pools against wholesalers), for 2022-2023 only.

Expect three families of ideas:
- **fast ideas** (days to weeks) from abnormal daily short flow;
- **slow ideas** (one to six months) from persistent shorting, short interest and short constraints;
- **conditioners:** short constraints that should strengthen overpricing anomalies.

## Questions to start from

These are starting points, not a checklist. Go well beyond them.

**Informed shorting or market making? (daily short volume)**
- Most off-exchange short volume is liquidity provision. What, within this data, separates directional shorting from it? Consider:
  - the off-exchange share of consolidated volume;
  - exempt short volume;
  - the size and sign of the day's move;
  - how stable the stock's short ratio usually is.
- Level, change or surprise: does a persistently high short ratio (relative to the stock's industry or its own history) predict something different from a sudden jump?
- Shorting into weakness (following the move, demanding liquidity) against shorting into strength (leaning against buyers, supplying liquidity). Which one is informed, and over what horizon?
- Does short flow lead price more in stocks where shorting is likely costly (high fails, high short interest, small size)?
- Dispersion: is shorting concentrated in one stock of an industry, or spread across it? Is a stock's short flow against its industry's short flow informative?
- Divergence: price rising while abnormal shorting rises, or price falling while shorting dries up.

**Short interest (2018 on: six in-sample years)**
- The classic levels: short interest as a share of shares outstanding, days to cover, and changes between reports. Which one adds most beyond the daily flow we already have?
- Publication as an event: the release date is known in advance. Do large unexpected changes move prices after `known`?
- Flow against stock: compare cumulative abnormal daily short volume over a reporting period with the change in short interest. What does a gap between them say (intraday round trips, covering, hidden positions)?
- Crowded shorts and squeezes: high short interest with a rising price, rising fails, or falling volume.
- Mark every thesis on this table as *short history*.

**Fails to deliver and threshold lists (borrow stress)**
- Persistent fails as a proxy for borrow scarcity: fails relative to shares outstanding, to volume, or to the stock's own history; the length of a fail run.
- Forced buy-ins: Reg SHO close-out after 13 settlement days. Do stocks with long fail runs see buying pressure?
- Fails after big price moves, and how quickly they clear.
- The publication lag is two to six weeks. Fast fail signals can't exist; think about slow constraint measures and conditioners.

**Where off-exchange volume trades (ATS, 2022-2023 only)**
- Dark-pool share against wholesaler share of volume, and their changes; average dark-pool trade size as a sign of institutional activity.
- Mark every thesis on this table as *short history*.

**Combinations within this cluster**
- A short-constraint index combining fails, short interest and the short ratio.
- Agreement and disagreement between flow (daily volume), positions (short interest) and stress (fails).
- Short-sale constraints as conditioners (after Miller 1977): do overpricing anomalies such as MAX, momentum's losers or high idiosyncratic volatility work better where shorting is constrained? List these under conditioners.
- Calendar effects in short flow: month end, option expiry, ex-dividend dates (dividend dates are in the daily bars).

## Pitfalls specific to this data

- **Off-exchange only.** The short ratio is not the share of all volume sold short. Its level drifts (median about 0.43 before 2019, 0.51 in 2023) and depends on the venue mix. Use ranks within a date, changes, or the stock's own history.
- **The sign can flip.** High off-exchange short volume often means retail buying, filled by wholesalers who sell short. State which mechanism a thesis relies on and what result would show the other one is at work.
- **Timing differs by source:**
  - daily short volume: the next session;
  - short interest: 10-14 calendar days after settlement;
  - fails-to-deliver: 2-6 weeks after settlement;
  - ATS: 3-5 weeks after the week.

  Always use `known`, never the trade, settlement or week date. The decision time is 15:30 of *t* ([decision 1](../decisions.md)); day *t*'s own prices come from the 15:30 snapshot.
- **Short history.** Short interest covers 2018-2023 and ATS 2022-2023. Their results will be noisy and can't be split cleanly into 2012-2019 and 2020-2023. Say so in the thesis.
- **Fails-to-deliver:**
  - a missing row means zero fails, except in the two missing half-months (2019-10-01 to 10-14 and 2023-08-15 to 08-31), where it means no data. Mask these by file period, not by calendar-day counts (card, section 4);
  - `quantity` is a balance, not a daily flow;
  - fails arise on long sales too.
- **Revisions.** Short interest and ATS rows are FINRA's latest versions; a few were revised after first publication.
- **No borrow data.** "Utilisation", "lendable supply" and "borrow cost" can only be proxies here. Name the proxy.
- **The smaller half of the universe** has noisier ratios and more fails. Rank or winsorise, and say which half a thesis should work in.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map of what has been tried, not as a target. Some used other data, shown in the "Other data" column.

- **Strongest: daily short-sale flow.** The persistent level of short flow (`dx_svr_slow`, 1.37 best, 1.24 median, one to six months), short volume net of retail-buy facilitation (`dx_svr_ex_retail`, 1.40, using intraday trade data) and shorting into weakness against shorting into strength (`dx_short_into_weakness`, 1.19).
- **Middle: fails-to-deliver as a short-constraint gauge** (`dx_ftd_constraint`, 0.60 best, 0.39 median).
- **Weak, on a thin sample: short interest.** Days to cover (0.30), implied covering (0.12), utilisation (0.08) and hedge-fund holdings minus short interest (−0.12) were tested on 2018-2019 only. The new window gives them six years.
- **Weak or negative: crossovers and calendar ideas.** Shorting on news days (0.36), before earnings (0.19), in a stock's peers (−0.11) and before ex-dividend dates (−0.18).
- **Strongly negative: a weekday pattern in heavily shorted names** (`dx_short_weekend`, −1.45 best, −1.47 median). It worked consistently in the opposite direction to the one predicted.

### The 14 old ideas that used short selling data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_svr_ex_retail` | short volume net of retail-buy facilitation | Intraday bars & trades | 1-4w | 1.40 | 1.25 | 6 |
| `dx_svr_slow` | the persistent level of short-sale flow |  | 1-6m | 1.37 | 1.24 | 6 |
| `dx_short_into_weakness` | liquidity-demanding against liquidity-supplying shorts |  | 1-2w | 1.19 | 0.95 | 6 |
| `dx_ftd_constraint` | fails-to-deliver as a short-constraint gauge |  | 1-3m | 0.60 | 0.39 | 6 |
| `dx_short_news_day` | shorting on news days (crossover) | News | 1-4w | 0.36 | 0.10 | 6 |
| `dx_si_dtc` | days to cover and short-interest changes (thin sample) |  | 2-8w | 0.30 | 0.19 | 6 |
| `dx_short_pre_ea` | abnormal shorting before earnings (crossover) | Earnings calendar & estimates, Intraday bars & trades | 1-4w | 0.19 | 0.00 | 6 |
| `dx_implied_covering` | covering pressure inferred from flow against stock (thin sample) |  | 1-4w | 0.12 | 0.01 | 6 |
| `dx_short_utilisation` | short interest against lendable supply (thin sample) | Institutional ownership | 1-3m | 0.08 | −0.06 | 6 |
| `dx_peer_short_flow` | shorting in a stock's peers | Peer & link graphs, Intraday bars & trades | 1-3m | −0.11 | −0.32 | 6 |
| `dx_arb_net_position` | hedge-fund holdings minus short interest (thin sample) | Institutional ownership | 1-3m | −0.12 | −0.20 | 6 |
| `dx_short_exdiv_cover` | covering ahead of ex-dividend dates | Dividends & index events | 1-2w | −0.18 | −0.61 | 6 |
| `dx_short_weekend` | weekday pattern in heavily shorted names |  | 1d | −1.45 | −1.47 | 6 |
| `dx_rule201_trigger` | Rule 201 trigger (15:30 low ≥10% below the previous close) against near misses (8-10%), held 1-4 sessions | Intraday bars & trades | 1-2d | not listed | not listed | 6 |

`dx_rule201_trigger` (in `src/veyra/research/alphas/dx/fl_short.py`) was tagged to the intraday cluster in the old catalogue, so it was missing here. It was evaluated (six variants, in the registry), but its result was not copied into this brief.
