# r2_in25_sell_abnormal_breadth__ctrl_phase

IN25 control for the earnings cycle: sessions since the name's latest SEC release (a new eps_sue or revenue_sue, known by 15:30), capped at 90; no score without a release in 126 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.36 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -69% / 14% / 13% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 2.28 |
| IC t-stat (Newey-West, 10 lags) | 5.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0053 / 6.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.18 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.33 | 0.13 |
| residual Sharpe after momentum and reversal | 0.36 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.31 |
| rank IC x 100 | 0.53 | 0.67 |
| IC t-stat | 5.81 | 5.96 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.35 |
| Sharpe, gross, best-net half-life | 0.31 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.35 | **0.36** | -0.06 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.33 | 0.32 | -0.06 | 0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | -0.34 | -0.01 | 0.04 | -0.17 | -0.30 | 0.11 | -0.36 | 0.06 | 0.32 | 0.24 | 0.38 | 0.23 | -0.35 | 0.37 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.33 | -1.44% | 1.71% | 13.6% |
| 2 | -0.72 | 0.35 | -1.12% | 1.43% | 11.3% |
| 5 | -0.73 | 0.22 | -1.15% | 1.24% | 9.9% |
| 10 | -0.56 | 0.23 | -0.83% | 0.92% | 7.3% |
| 20 | -0.33 | 0.28 | -0.49% | 0.64% | 5.1% |
| 40 | -0.17 | 0.30 | -0.26% | 0.46% | 3.7% |
| 60 | -0.11 | 0.31 | -0.18% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.50 | 0.44 | 0.41 | 0.38 | 0.37 | 0.34 | 0.32 | 0.32 | 0.29 | 0.27 | 0.25 | 0.24 | 0.24 | 0.22 | 0.18 | 0.17 | 0.15 | 0.12 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 0.35 | -1.10 | 1.10 | -0.60 | 0.20 | -0.50 |
| 2013 | 0.02 | -1.10 | -2.65 | -1.26 | -2.97 | 0.39 | -0.27 |
| 2014 | 0.71 | -0.81 | -2.06 | -0.54 | -2.00 | 1.01 | 0.46 |
| 2015 | -0.10 | -1.41 | -2.53 | -2.28 | -3.64 | 0.80 | 0.30 |
| 2016 | 0.93 | 1.42 | 0.27 | 0.71 | -0.58 | 1.31 | 0.86 |
| 2017 | 1.06 | 0.88 | -0.33 | 1.79 | 0.28 | -0.64 | -1.11 |
| 2018 | 0.03 | -0.49 | -1.66 | -0.99 | -2.34 | -0.91 | -1.38 |
| 2019 | 0.34 | 1.51 | 0.37 | 0.22 | -1.11 | -0.21 | -0.68 |
| 2020 | 1.50 | 3.15 | 2.41 | 4.45 | 3.66 | -0.38 | -0.67 |
| 2021 | 0.13 | -1.35 | -2.18 | -1.94 | -2.87 | 1.63 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.35

- Top 1% of name-days: -69% of the gross P&L (14% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.66% against 0.55%).
- Against the market: long side 0.47% a year (Sharpe 0.40), short side 0.09% (Sharpe 0.10; positive = its names lagged the market); long share 84%. Raw: long 8.33%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.42% | 0.50 | 0.32 |
| mid | -51% | -0.28% | -0.31 | 0.33 |
| high | 74% | 0.41% | 0.55 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | -0.038% | -7.0% | 442 |
| LRN@2007-12-13 | LRN | 0.038% | 6.9% | 2301 |
| NFLX@2004-01-02 | NFLX | 0.037% | 6.7% | 2517 |
| OMER@2009-10-08 | OMER | 0.037% | 6.6% | 1742 |
| ACAT@2004-01-02 |  | -0.035% | -6.3% | 1178 |
| SNAP@2017-03-02 | SNAP | 0.034% | 6.2% | 924 |
| LE@2014-04-07 | LE | 0.034% | 6.1% | 1536 |
| SWN@2004-01-02 | SWN | -0.033% | -6.0% | 1702 |
| BE@2018-07-25 | BE | -0.032% | -5.7% | 547 |
| SONC@2004-01-02 |  | 0.031% | 5.7% | 1758 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2149% | -3.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00054 | 295.4% | -0.1593% | -2.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00192 | 76.6% | 0.1470% | 2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00117 | 120.1% | -0.1400% | -2.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00185 | -74.4% | -0.1379% | -2.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00170 | 76.2% | 0.1298% | 2.4% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00213 | -60.4% | -0.1284% | -2.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00165 | 73.9% | 0.1216% | 2.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1208% | -2.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00172 | 68.7% | 0.1184% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -154% of the gross P&L (13% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.61% against 0.52%).
- Against the market: long side 0.54% a year (Sharpe 0.48), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 103%. Raw: long 8.40%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 0.57% | 0.68 | 0.32 |
| mid | -70% | -0.36% | -0.41 | 0.33 |
| high | 61% | 0.32% | 0.43 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAT@2004-01-02 |  | -0.038% | -7.3% | 1178 |
| MOV@2004-01-02 | MOV | 0.038% | 7.2% | 2351 |
| NFLX@2004-01-02 | NFLX | 0.038% | 7.2% | 2517 |
| LCC@2005-09-27 | AAL | 0.036% | 7.0% | 2516 |
| ADPT@2014-06-25 | ADPT | -0.036% | -6.9% | 442 |
| RH@2012-11-02 | RH | 0.035% | 6.7% | 2055 |
| LE@2014-04-07 | LE | 0.035% | 6.6% | 1532 |
| OMER@2009-10-08 | OMER | 0.034% | 6.5% | 1742 |
| SONC@2004-01-02 |  | 0.032% | 6.2% | 1758 |
| SCSS@2004-01-02 | SNBR | 0.031% | 5.9% | 2442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2067% | -4.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00193 | 76.6% | 0.1478% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1452% | -2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00116 | 120.1% | -0.1399% | -2.7% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00184 | -74.4% | -0.1367% | -2.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00170 | 76.2% | 0.1293% | 2.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00164 | 73.9% | 0.1211% | 2.3% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00199 | -60.4% | -0.1199% | -2.3% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00197 | 60.2% | 0.1184% | 2.3% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00168 | 68.7% | 0.1156% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.39 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **55,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
