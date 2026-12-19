# r2_al23_rec_event_surge__rows

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; class-weighted product rows instead of events in the trailing 6 months (catalogue size?).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.50 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 18% / 64% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.79% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.48 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.49 | 0.48 |
| residual Sharpe after momentum and reversal | 0.57 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.44 |
| rank IC x 100 | 0.01 | -0.10 |
| IC t-stat | 0.05 | -0.55 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.64 |
| Sharpe, gross, best-net half-life | 0.51 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.30 |
| best-net half-life | 2 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.51 | **0.57** | -0.08 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.49 | 0.55 | -0.08 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | 0.01 | -0.01 | -0.01 | -0.03 | -0.10 | 0.04 | -0.03 | -0.06 | 0.03 | 0.00 | -0.03 | -0.02 | -0.07 | 0.03 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.49 | 0.82% | 0.47% | 3.7% |
| 2 | 0.30 | 0.51 | 0.91% | 0.44% | 3.5% |
| 5 | 0.28 | 0.48 | 0.86% | 0.41% | 3.2% |
| 10 | 0.27 | 0.46 | 0.82% | 0.38% | 3.0% |
| 20 | 0.23 | 0.42 | 0.71% | 0.35% | 2.8% |
| 40 | 0.10 | 0.28 | 0.28% | 0.32% | 2.6% |
| 60 | -0.03 | 0.16 | -0.08% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | 0.07 | 0.08 | 0.09 | 0.03 | 0.01 | -0.03 | -0.01 | 0.01 | -0.01 | -0.04 | -0.10 | -0.09 | -0.08 | -0.04 | -0.04 | -0.05 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.10 | 0.46 | 0.14 | 0.54 | 0.21 | 0.46 | 0.14 |
| 2014 | 0.55 | 0.77 | 0.45 | 0.89 | 0.57 | 0.77 | 0.45 |
| 2015 | 0.21 | 1.70 | 1.47 | 1.61 | 1.36 | 1.70 | 1.47 |
| 2016 | 0.32 | 0.71 | 0.49 | 0.30 | 0.08 | 0.71 | 0.49 |
| 2017 | -0.86 | -1.00 | -1.22 | -0.83 | -1.05 | -1.00 | -1.22 |
| 2018 | 0.21 | -1.52 | -1.76 | -1.57 | -1.83 | -1.52 | -1.76 |
| 2019 | -0.65 | 1.39 | 1.19 | 1.27 | 1.05 | 1.39 | 1.19 |
| 2020 | 0.61 | 1.25 | 1.08 | 1.41 | 1.23 | 1.25 | 1.08 |
| 2021 | -0.21 | 0.81 | 0.60 | 0.80 | 0.57 | 0.81 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.51

- Top 1% of name-days: 95% of the gross P&L (18% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.49% against 1.57%).
- Against the market: long side 0.78% a year (Sharpe 0.17), short side 0.79% (Sharpe 0.16; positive = its names lagged the market); long share 50%. Raw: long 7.68%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.21% | 0.68 | 0.18 |
| mid | -5% | -0.08% | -0.05 | 0.20 |
| high | 28% | 0.45% | 0.20 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.382% | 24.3% | 1302 |
| RDYN@2006-06-28 | CSII | 0.213% | 13.5% | 1616 |
| COO@2004-01-02 | COO | 0.207% | 13.1% | 2266 |
| ICUI@2004-01-02 | ICUI | 0.192% | 12.2% | 2266 |
| MYL@2004-01-02 |  | 0.182% | 11.6% | 1993 |
| STJ@2004-01-02 |  | -0.173% | -11.0% | 1028 |
| LCI@2004-01-02 | LCI | 0.167% | 10.6% | 1639 |
| DF@2004-01-02 | DF | -0.166% | -10.6% | 1510 |
| VRX@2004-01-02 | BHC | 0.163% | 10.3% | 2266 |
| MMSI@2004-01-02 | MMSI | -0.162% | -10.3% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01957 | -60.0% | 1.1741% | 7.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01712 | -54.0% | 0.9248% | 5.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01554 | -51.5% | 0.7995% | 5.1% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01305 | -58.7% | 0.7661% | 4.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01580 | 46.8% | -0.7395% | -4.7% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01730 | -38.4% | -0.6646% | -4.2% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.01495 | -44.4% | -0.6641% | -4.2% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01729 | 38.3% | -0.6629% | -4.2% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01500 | 44.0% | -0.6598% | -4.2% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | 0.01503 | 40.6% | 0.6102% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 90% of the gross P&L (18% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.46% against 1.52%).
- Against the market: long side 0.90% a year (Sharpe 0.20), short side 0.62% (Sharpe 0.13; positive = its names lagged the market); long share 59%. Raw: long 7.80%, short -6.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.16% | 0.66 | 0.18 |
| mid | -12% | -0.19% | -0.11 | 0.20 |
| high | 36% | 0.55% | 0.25 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.362% | 23.8% | 1302 |
| COO@2004-01-02 | COO | 0.227% | 14.9% | 2266 |
| RDYN@2006-06-28 | CSII | 0.214% | 14.1% | 1616 |
| GE@2004-01-02 | GE | 0.183% | 12.1% | 2266 |
| IVC@2004-01-02 | IVC | 0.175% | 11.5% | 1510 |
| MMSI@2004-01-02 | MMSI | -0.168% | -11.1% | 2266 |
| LCI@2004-01-02 | LCI | 0.167% | 11.0% | 1639 |
| SPNC@2004-01-02 |  | -0.165% | -10.8% | 842 |
| AKN@2004-11-24 | AKRX | 0.165% | 10.8% | 1510 |
| MYL@2004-01-02 |  | 0.165% | 10.8% | 1993 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01953 | -60.0% | 1.1721% | 7.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01675 | -54.0% | 0.9044% | 6.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01546 | -51.5% | 0.7954% | 5.2% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01509 | 52.6% | -0.7941% | -5.2% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01302 | -58.7% | 0.7646% | 5.0% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01580 | 46.8% | -0.7392% | -4.9% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01732 | -38.4% | -0.6654% | -4.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.01490 | -44.4% | -0.6622% | -4.4% |  |
| 2017-11-02 | THS@2005-06-28 | THS | 0.01840 | -35.2% | -0.6468% | -4.3% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01630 | 38.3% | -0.6248% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.00 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **78,171**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
