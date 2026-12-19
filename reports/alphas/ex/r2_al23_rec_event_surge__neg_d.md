# r2_al23_rec_event_surge__neg_d

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; surges only, x = min(-SURGE, 0); recomputed every session.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.80 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.85 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 16% / 54% |
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 4.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 4.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.28 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 2.05% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.65 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.70 | 0.56 |
| residual Sharpe after momentum and reversal | 0.80 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.52 |
| rank IC x 100 | 0.89 | 0.27 |
| IC t-stat | 4.40 | 1.94 |
| P&L t-stat, gross, unsmoothed | 2.28 | 1.85 |
| Sharpe, gross, best-net half-life | 0.87 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.52 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.87 | **0.80** | 0.08 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.70 | 0.66 | 0.08 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.06 | 0.06 | 0.03 | -0.02 | -0.03 | 0.12 | -0.03 | 0.11 | -0.01 | -0.07 | -0.11 | -0.08 | -0.12 | 0.03 | 0.04 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.70 | 1.34% | 0.55% | 4.4% |
| 2 | 0.52 | 0.73 | 1.55% | 0.41% | 3.3% |
| 5 | 0.62 | 0.82 | 1.88% | 0.37% | 2.9% |
| 10 | 0.68 | 0.87 | 2.05% | 0.34% | 2.7% |
| 20 | 0.68 | 0.86 | 2.03% | 0.32% | 2.5% |
| 40 | 0.58 | 0.76 | 1.72% | 0.30% | 2.4% |
| 60 | 0.47 | 0.65 | 1.39% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.86 | 0.87 | 0.85 | 0.87 | 0.90 | 0.92 | 0.93 | 0.95 | 0.95 | 0.92 | 0.97 | 0.94 | 0.94 | 0.95 | 0.93 | 0.93 | 0.94 | 0.92 | 0.92 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.55 | -0.74 | -0.86 | -0.70 | -0.85 | -0.74 | -0.86 |
| 2013 | 0.51 | 0.27 | 0.03 | 0.23 | -0.14 | 0.27 | 0.03 |
| 2014 | 1.28 | 0.74 | 0.49 | 0.33 | -0.02 | 0.74 | 0.49 |
| 2015 | 0.83 | 2.27 | 2.07 | 2.14 | 1.86 | 2.27 | 2.07 |
| 2016 | 1.05 | 0.67 | 0.46 | 0.22 | -0.05 | 0.67 | 0.46 |
| 2017 | 0.00 | -1.26 | -1.44 | -1.47 | -1.71 | -1.26 | -1.44 |
| 2018 | 0.80 | 0.62 | 0.41 | 0.14 | -0.16 | 0.62 | 0.41 |
| 2019 | 0.76 | 2.31 | 2.15 | 2.17 | 1.96 | 2.31 | 2.15 |
| 2020 | 1.07 | 1.90 | 1.70 | 2.17 | 1.89 | 1.90 | 1.70 |
| 2021 | 1.80 | 0.34 | 0.16 | 0.47 | 0.22 | 0.34 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.87

- Top 1% of name-days: 10% of the gross P&L (16% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.45% against 2.61%).
- Against the market: long side 1.49% a year (Sharpe 0.35), short side 1.12% (Sharpe 0.23; positive = its names lagged the market); long share 57%. Raw: long 8.48%, short -5.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.46% | 0.27 | 0.19 |
| mid | 57% | 1.48% | 0.79 | 0.22 |
| high | 26% | 0.67% | 0.36 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.434% | 16.6% | 1302 |
| RDYN@2006-06-28 | CSII | 0.314% | 12.0% | 1616 |
| AKN@2004-11-24 | AKRX | 0.218% | 8.4% | 1517 |
| ENDP@2004-01-02 | ENDP | 0.179% | 6.9% | 1704 |
| ABT@2004-01-02 | ABT | -0.176% | -6.8% | 2273 |
| WPI@2004-01-02 |  | -0.160% | -6.1% | 1872 |
| HTWR@2009-02-25 |  | 0.153% | 5.9% | 826 |
| MYL@2004-01-02 |  | 0.150% | 5.8% | 2000 |
| ALGN@2004-01-02 | ALGN | 0.146% | 5.6% | 1989 |
| ABMD@2004-01-02 | ABMD | 0.144% | 5.5% | 2273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02194 | -60.0% | 1.3162% | 5.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01888 | -54.0% | 1.0199% | 3.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01877 | -51.5% | 0.9662% | 3.7% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01481 | -58.7% | 0.8694% | 3.3% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01544 | 46.8% | -0.7224% | -2.8% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01825 | 38.3% | -0.6998% | -2.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01537 | -44.4% | 0.6829% | 2.6% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01809 | -35.5% | 0.6422% | 2.5% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.01744 | -36.7% | 0.6401% | 2.5% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01146 | 55.3% | -0.6335% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: 20% of the gross P&L (16% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.96% against 2.12%).
- Against the market: long side 1.30% a year (Sharpe 0.30), short side 0.82% (Sharpe 0.17; positive = its names lagged the market); long share 61%. Raw: long 8.29%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.30% | 0.18 | 0.19 |
| mid | 68% | 1.44% | 0.77 | 0.22 |
| high | 18% | 0.38% | 0.20 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.390% | 18.4% | 1302 |
| RDYN@2006-06-28 | CSII | 0.304% | 14.4% | 1616 |
| AKN@2004-11-24 | AKRX | 0.220% | 10.4% | 1517 |
| ABMD@2004-01-02 | ABMD | 0.201% | 9.5% | 2273 |
| ABT@2004-01-02 | ABT | -0.199% | -9.4% | 2273 |
| ENDP@2004-01-02 | ENDP | 0.161% | 7.6% | 1704 |
| MYL@2004-01-02 |  | 0.161% | 7.6% | 2000 |
| ICUI@2004-01-02 | ICUI | -0.158% | -7.4% | 2273 |
| CNMD@2004-01-02 | CNMD | -0.148% | -7.0% | 2273 |
| ALGN@2004-01-02 | ALGN | 0.144% | 6.8% | 1969 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02001 | -60.0% | 1.2006% | 5.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01858 | -54.0% | 1.0035% | 4.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01884 | -51.5% | 0.9695% | 4.6% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01584 | -58.7% | 0.9300% | 4.4% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01438 | 52.6% | -0.7566% | -3.6% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01435 | 46.8% | -0.6712% | -3.2% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01749 | 38.3% | -0.6707% | -3.2% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.01790 | -36.7% | 0.6568% | 3.1% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.01806 | 36.0% | -0.6508% | -3.1% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01803 | -35.5% | 0.6401% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.05 | 0.92 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **77,772**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
