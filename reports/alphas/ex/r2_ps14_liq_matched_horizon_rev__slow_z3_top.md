# r2_ps14_liq_matched_horizon_rev__slow_z3_top

__slow_z3 within the more liquid half.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.35** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.19 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.35 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 16% / 14% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.19 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 15.6% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / 1.06% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.35 | 1.14 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.07 | 0.99 |
| residual Sharpe after momentum and reversal | 1.19 | 1.04 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.14 |
| rank IC x 100 | 0.08 | 0.13 |
| IC t-stat | 1.53 | 2.21 |
| P&L t-stat, gross, unsmoothed | 2.93 | 2.86 |
| Sharpe, gross, best-net half-life | 1.04 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.35 | **1.19** | -0.03 | 0.48 | 0.57 |
| unsmoothed (h0) | 1.07 | 0.75 | -0.01 | 0.41 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | -0.10 | -0.13 | 0.08 | 0.17 | -0.40 | -0.44 | -0.15 | -0.22 | 0.23 | 0.26 | 0.22 | 0.20 | -0.13 | 0.46 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.52 | 1.07 | -8.16% | 10.38% | 82.4% |
| 2 | -1.19 | 1.35 | -2.83% | 5.79% | 46.0% |
| 5 | -0.40 | 1.34 | -0.97% | 3.93% | 31.2% |
| 10 | -0.02 | 1.26 | -0.05% | 2.81% | 22.3% |
| 20 | 0.10 | 1.04 | 0.25% | 1.96% | 15.6% |
| 40 | 0.03 | 0.70 | 0.08% | 1.36% | 10.8% |
| 60 | -0.05 | 0.50 | -0.12% | 1.10% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.08 | 0.07 | 0.04 | 0.10 | 0.06 | 0.03 | 0.05 | 0.08 | 0.04 | 0.00 | -0.06 | 0.03 | 0.02 | 0.06 | -0.00 | 0.03 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.02 | -2.42 | 2.07 | -5.24 | 2.96 | 1.41 |
| 2013 | 0.17 | 3.86 | -1.11 | 2.86 | -6.41 | 1.81 | 0.21 |
| 2014 | 0.17 | 1.22 | -3.11 | 0.79 | -7.09 | 0.68 | -0.86 |
| 2015 | 0.01 | 1.69 | -2.49 | 1.21 | -6.21 | -0.12 | -1.41 |
| 2016 | 0.04 | 0.65 | -2.74 | 0.15 | -5.67 | 2.20 | 0.78 |
| 2017 | -0.04 | -0.07 | -3.99 | -0.18 | -7.59 | 0.01 | -1.32 |
| 2018 | 0.10 | 2.11 | -1.13 | 1.27 | -4.68 | 1.51 | 0.36 |
| 2019 | -0.00 | 0.95 | -2.55 | 0.44 | -6.12 | 1.44 | 0.25 |
| 2020 | 0.21 | 2.13 | 1.00 | 2.20 | 0.17 | 1.03 | 0.60 |
| 2021 | -0.18 | 0.82 | -1.31 | 0.36 | -3.66 | 0.94 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.35

- Top 1% of name-days: 56% of the gross P&L (16% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 3.21% against 3.22%).
- Against the market: long side 1.88% a year (Sharpe 0.48), short side 1.34% (Sharpe 0.30; positive = its names lagged the market); long share 58%. Raw: long 9.76%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.43 | 0.00 |
| mid | 29% | 0.93% | 0.95 | 0.29 |
| high | 71% | 2.29% | 1.18 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CEY@2004-01-02 | FIS | 0.105% | 3.3% | 2517 |
| MA@2006-05-25 | MA | 0.090% | 2.8% | 2517 |
| CME@2004-01-02 | CME | -0.081% | -2.5% | 2517 |
| RJF@2004-01-02 | RJF | 0.069% | 2.2% | 2517 |
| DOV@2004-01-02 | DOV | 0.069% | 2.1% | 2439 |
| LBTYK@2005-09-07 | LBTYK | 0.068% | 2.1% | 1550 |
| SC@2014-01-23 | SC | 0.066% | 2.0% | 1387 |
| VMW@2007-08-14 | VMW | 0.066% | 2.0% | 2517 |
| UNP@2004-01-02 | UNP | 0.065% | 2.0% | 2517 |
| AMTD@2004-01-02 |  | -0.063% | -2.0% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00622 | 42.1% | -0.2618% | -0.8% |  |
| 2015-08-24 | ATG@2004-01-02 | GAS | 0.00837 | 28.3% | 0.2369% | 0.7% |  |
| 2020-12-21 | RP@2010-08-12 | RP | 0.00816 | 28.7% | 0.2346% | 0.7% |  |
| 2020-03-30 | SRCL@2004-01-02 | SRCL | 0.01462 | 15.6% | 0.2284% | 0.7% |  |
| 2017-01-19 | CSX@2004-01-02 | CSX | -0.00974 | 23.4% | -0.2280% | -0.7% |  |
| 2020-03-16 | MPWR@2004-11-19 | MPWR | -0.00977 | -20.3% | 0.1981% | 0.6% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00760 | -25.8% | -0.1958% | -0.6% |  |
| 2017-10-02 | FNF@2006-10-25 | FNF | 0.00708 | -27.5% | -0.1948% | -0.6% |  |
| 2013-06-07 | IRM@2004-01-02 | IRM | 0.01199 | -15.8% | -0.1899% | -0.6% |  |
| 2021-06-09 | CCC@2018-11-02 | CLVT | -0.00962 | -19.6% | 0.1886% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 47% of the gross P&L (10% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.48% against 2.48%).
- Against the market: long side 1.18% a year (Sharpe 0.29), short side 1.31% (Sharpe 0.29; positive = its names lagged the market); long share 47%. Raw: long 9.06%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 20% | 0.50% | 0.50 | 0.29 |
| high | 80% | 1.98% | 1.04 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CME@2004-01-02 | CME | -0.088% | -3.6% | 2185 |
| ROP@2004-01-02 | ROP | 0.073% | 2.9% | 2478 |
| CEY@2004-01-02 | FIS | 0.073% | 2.9% | 2002 |
| LUK@2004-01-02 | JEF | 0.068% | 2.7% | 1318 |
| GIS@2004-01-02 | GIS | 0.067% | 2.7% | 2209 |
| MA@2006-05-25 | MA | 0.066% | 2.7% | 2323 |
| ZMH@2004-01-02 | ZBH | -0.065% | -2.6% | 1839 |
| MTB@2004-01-02 | MTB | 0.065% | 2.6% | 2414 |
| TMO@2004-01-02 | TMO | 0.064% | 2.6% | 2425 |
| BK@2004-01-02 | BK | -0.062% | -2.5% | 2286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | MTB@2004-01-02 | MTB | 0.01089 | 25.1% | 0.2734% | 1.1% |  |
| 2015-08-24 | ATG@2004-01-02 | GAS | 0.00937 | 28.3% | 0.2651% | 1.1% |  |
| 2018-05-01 | COMM@2013-10-25 | COMM | 0.00941 | -27.8% | -0.2616% | -1.1% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00608 | 42.1% | -0.2558% | -1.0% |  |
| 2020-03-24 | MGA@2004-01-02 | MGA | 0.00975 | 20.3% | 0.1980% | 0.8% |  |
| 2021-03-18 | HIG@2004-01-02 | HIG | -0.01035 | 18.7% | -0.1936% | -0.8% |  |
| 2020-03-30 | SRCL@2004-01-02 | SRCL | 0.01231 | 15.6% | 0.1922% | 0.8% |  |
| 2014-04-30 | POM@2004-01-02 | POM | -0.01100 | 17.4% | -0.1916% | -0.8% |  |
| 2013-01-29 | VMW@2007-08-14 | VMW | -0.00880 | -21.5% | 0.1895% | 0.8% |  |
| 2020-03-09 | PRSP@2004-01-02 | PB | -0.00848 | -22.1% | 0.1877% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.10 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **12,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
