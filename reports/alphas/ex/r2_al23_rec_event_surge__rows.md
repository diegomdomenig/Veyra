# r2_al23_rec_event_surge__rows

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; class-weighted product rows instead of events in the trailing 6 months (catalogue size?).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.57 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.49 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 95% / 18% / 63% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.80% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.47 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.47 |
| residual Sharpe after momentum and reversal | 0.57 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.43 |
| rank IC x 100 | -0.04 | -0.08 |
| IC t-stat | -0.21 | -0.42 |
| P&L t-stat, gross, unsmoothed | 1.64 | 1.61 |
| Sharpe, gross, best-net half-life | 0.51 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.30 |
| best-net half-life | 2 | 0 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.51 | **0.57** | -0.08 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.48 | 0.54 | -0.08 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | 0.02 | -0.01 | -0.02 | -0.03 | -0.11 | 0.04 | -0.03 | -0.06 | 0.03 | -0.00 | -0.03 | -0.03 | -0.07 | 0.03 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.48 | 0.79% | 0.47% | 3.7% |
| 2 | 0.29 | 0.51 | 0.90% | 0.44% | 3.5% |
| 5 | 0.28 | 0.48 | 0.86% | 0.41% | 3.2% |
| 10 | 0.28 | 0.47 | 0.86% | 0.38% | 3.0% |
| 20 | 0.27 | 0.46 | 0.82% | 0.35% | 2.8% |
| 40 | 0.14 | 0.32 | 0.41% | 0.32% | 2.6% |
| 60 | 0.01 | 0.20 | 0.04% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.00 | 0.03 | 0.04 | 0.04 | -0.00 | -0.02 | -0.05 | -0.03 | -0.01 | -0.03 | -0.07 | -0.12 | -0.12 | -0.09 | -0.06 | -0.04 | -0.06 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.25 | 0.60 | 0.29 | 0.63 | 0.30 | 0.60 | 0.29 |
| 2014 | 0.55 | 0.98 | 0.65 | 0.98 | 0.65 | 0.98 | 0.65 |
| 2015 | 0.22 | 1.72 | 1.48 | 1.62 | 1.37 | 1.72 | 1.48 |
| 2016 | 0.30 | 0.60 | 0.38 | 0.23 | 0.01 | 0.60 | 0.38 |
| 2017 | -1.01 | -0.92 | -1.14 | -0.78 | -1.00 | -0.92 | -1.14 |
| 2018 | 0.20 | -1.54 | -1.78 | -1.59 | -1.85 | -1.54 | -1.78 |
| 2019 | -0.65 | 1.39 | 1.18 | 1.26 | 1.05 | 1.39 | 1.18 |
| 2020 | 0.59 | 1.29 | 1.12 | 1.44 | 1.26 | 1.29 | 1.12 |
| 2021 | -0.32 | 0.52 | 0.31 | 0.57 | 0.34 | 0.52 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.51

- Top 1% of name-days: 95% of the gross P&L (18% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.47% against 1.56%).
- Against the market: long side 0.75% a year (Sharpe 0.17), short side 0.80% (Sharpe 0.17; positive = its names lagged the market); long share 48%. Raw: long 7.65%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.20% | 0.68 | 0.18 |
| mid | -8% | -0.12% | -0.07 | 0.20 |
| high | 31% | 0.48% | 0.22 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.377% | 24.2% | 1302 |
| RDYN@2006-06-28 | CSII | 0.218% | 14.0% | 1616 |
| COO@2004-01-02 | COO | 0.206% | 13.2% | 2266 |
| ICUI@2004-01-02 | ICUI | 0.192% | 12.3% | 2266 |
| MMSI@2004-01-02 | MMSI | -0.189% | -12.2% | 2266 |
| MYL@2004-01-02 |  | 0.183% | 11.7% | 1993 |
| IART@2004-01-02 | IART | 0.165% | 10.6% | 2266 |
| SPNC@2004-01-02 |  | -0.165% | -10.6% | 842 |
| DF@2004-01-02 | DF | -0.165% | -10.6% | 1510 |
| LCI@2004-01-02 | LCI | 0.164% | 10.5% | 1639 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01930 | -60.0% | 1.1582% | 7.4% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01691 | -54.0% | 0.9131% | 5.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01547 | -51.5% | 0.7961% | 5.1% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01305 | -58.7% | 0.7663% | 4.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01585 | 46.8% | -0.7419% | -4.8% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01728 | -38.4% | -0.6635% | -4.3% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.01493 | -44.4% | -0.6632% | -4.3% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01495 | 44.0% | -0.6575% | -4.2% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01694 | 38.3% | -0.6496% | -4.2% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | 0.01499 | 40.6% | 0.6087% | 3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 88% of the gross P&L (18% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.41% against 1.48%).
- Against the market: long side 0.85% a year (Sharpe 0.19), short side 0.63% (Sharpe 0.13; positive = its names lagged the market); long share 58%. Raw: long 7.75%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.13% | 0.64 | 0.18 |
| mid | -15% | -0.23% | -0.13 | 0.20 |
| high | 39% | 0.58% | 0.27 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.357% | 24.0% | 1302 |
| COO@2004-01-02 | COO | 0.226% | 15.2% | 2266 |
| RDYN@2006-06-28 | CSII | 0.219% | 14.8% | 1616 |
| MMSI@2004-01-02 | MMSI | -0.201% | -13.6% | 2266 |
| IVC@2004-01-02 | IVC | 0.189% | 12.8% | 1510 |
| GE@2004-01-02 | GE | 0.179% | 12.1% | 2266 |
| SPNC@2004-01-02 |  | -0.171% | -11.5% | 842 |
| MYL@2004-01-02 |  | 0.166% | 11.2% | 1993 |
| AKN@2004-11-24 | AKRX | 0.165% | 11.1% | 1510 |
| LCI@2004-01-02 | LCI | 0.164% | 11.1% | 1639 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01927 | -60.0% | 1.1562% | 7.8% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01655 | -54.0% | 0.8939% | 6.0% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01512 | 52.6% | -0.7956% | -5.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01541 | -51.5% | 0.7928% | 5.3% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01303 | -58.7% | 0.7649% | 5.2% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01585 | 46.8% | -0.7417% | -5.0% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01730 | -38.4% | -0.6643% | -4.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.01488 | -44.4% | -0.6613% | -4.5% |  |
| 2017-11-02 | THS@2005-06-28 | THS | 0.01825 | -35.2% | -0.6416% | -4.3% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01618 | 38.3% | -0.6206% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.03 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **25,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
