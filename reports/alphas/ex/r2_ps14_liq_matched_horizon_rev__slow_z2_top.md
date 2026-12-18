# r2_ps14_liq_matched_horizon_rev__slow_z2_top

__slow_z2 within the more liquid half.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.34** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.22 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.34 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 17% / 17% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.98 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 18.7% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 1.04% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.08 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.74 | 0.62 |
| residual Sharpe after momentum and reversal | 1.22 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.34 | 1.09 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.98 | 1.50 |
| P&L t-stat, gross, unsmoothed | 2.09 | 1.87 |
| Sharpe, gross, best-net half-life | 1.03 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.06 |
| best-net half-life | 20 | 40 |
| style R² | 0.47 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.34 | **1.22** | -0.08 | 0.47 | 0.54 |
| unsmoothed (h0) | 0.74 | 0.36 | -0.03 | 0.38 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.27 | -0.09 | -0.13 | 0.08 | 0.17 | -0.39 | -0.47 | -0.14 | -0.22 | 0.22 | 0.26 | 0.22 | 0.19 | -0.13 | 0.47 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.75 | 0.74 | -11.05% | 12.52% | 99.4% |
| 2 | -1.73 | 1.29 | -4.24% | 7.16% | 56.8% |
| 5 | -0.71 | 1.34 | -1.75% | 4.80% | 38.1% |
| 10 | -0.24 | 1.26 | -0.58% | 3.41% | 27.0% |
| 20 | -0.06 | 1.03 | -0.14% | 2.36% | 18.7% |
| 40 | -0.09 | 0.68 | -0.22% | 1.63% | 12.9% |
| 60 | -0.15 | 0.48 | -0.38% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.11 | 0.05 | 0.07 | 0.00 | 0.07 | 0.00 | 0.00 | 0.07 | 0.06 | 0.02 | -0.04 | -0.04 | 0.02 | 0.07 | 0.08 | -0.04 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.52 | -1.14 | 2.10 | -7.42 | 3.15 | 1.32 |
| 2013 | -0.03 | 3.08 | -0.92 | 1.28 | -10.50 | 1.66 | -0.25 |
| 2014 | 0.24 | 1.38 | -2.08 | 0.60 | -8.74 | 0.73 | -1.06 |
| 2015 | 0.07 | 1.31 | -2.16 | 0.87 | -8.14 | -0.03 | -1.57 |
| 2016 | 0.05 | 1.07 | -1.84 | -0.37 | -7.80 | 2.06 | 0.40 |
| 2017 | -0.11 | -0.08 | -3.28 | -0.03 | -8.99 | -0.19 | -1.76 |
| 2018 | 0.16 | 2.12 | -0.52 | 0.85 | -5.99 | 1.42 | 0.05 |
| 2019 | -0.24 | 1.23 | -1.63 | -0.40 | -8.05 | 1.39 | -0.01 |
| 2020 | 0.27 | 2.02 | 1.13 | 2.30 | -0.06 | 1.19 | 0.71 |
| 2021 | -0.15 | 0.72 | -1.05 | -0.74 | -5.96 | 0.78 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.34

- Top 1% of name-days: 62% of the gross P&L (17% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.34 (return a year 3.30% against 3.30%).
- Against the market: long side 1.96% a year (Sharpe 0.52), short side 1.35% (Sharpe 0.31; positive = its names lagged the market); long share 59%. Raw: long 9.83%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.39 | 0.00 |
| mid | 28% | 0.92% | 0.93 | 0.29 |
| high | 72% | 2.38% | 1.21 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CEY@2004-01-02 | FIS | 0.094% | 2.8% | 2517 |
| LBTYK@2005-09-07 | LBTYK | 0.078% | 2.4% | 1822 |
| VMW@2007-08-14 | VMW | 0.074% | 2.2% | 2517 |
| RJF@2004-01-02 | RJF | 0.072% | 2.2% | 2517 |
| MA@2006-05-25 | MA | 0.070% | 2.1% | 2517 |
| UNH@2004-01-02 | UNH | 0.062% | 1.9% | 2517 |
| D@2004-01-02 | D | 0.060% | 1.8% | 2517 |
| NTRS@2004-01-02 | NTRS | 0.059% | 1.8% | 2517 |
| PSXw@2012-04-12 | PSX | -0.059% | -1.8% | 2136 |
| SC@2014-01-23 | SC | 0.059% | 1.8% | 1649 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00603 | -44.4% | 0.2678% | 0.8% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00617 | 42.1% | -0.2594% | -0.8% |  |
| 2017-01-19 | CSX@2004-01-02 | CSX | -0.01052 | 23.4% | -0.2463% | -0.7% |  |
| 2013-06-07 | IRM@2004-01-02 | IRM | 0.01483 | -15.8% | -0.2349% | -0.7% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.00847 | 26.4% | 0.2241% | 0.7% |  |
| 2020-03-09 | PRSP@2004-01-02 | PB | -0.00906 | -22.1% | 0.2006% | 0.6% |  |
| 2020-03-16 | UNH@2004-01-02 | UNH | -0.01121 | -17.3% | 0.1938% | 0.6% |  |
| 2020-03-16 | MPWR@2004-11-19 | MPWR | -0.00949 | -20.3% | 0.1924% | 0.6% |  |
| 2020-03-30 | SRCL@2004-01-02 | SRCL | 0.01182 | 15.6% | 0.1845% | 0.6% |  |
| 2015-08-24 | ATG@2004-01-02 | GAS | 0.00652 | 28.3% | 0.1845% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 34% of the gross P&L (10% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 1.74% against 1.73%).
- Against the market: long side 0.91% a year (Sharpe 0.23), short side 0.83% (Sharpe 0.19; positive = its names lagged the market); long share 52%. Raw: long 8.78%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -2% | -0.03% | -0.03 | 0.29 |
| high | 102% | 1.76% | 0.92 | 0.71 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NSC@2004-01-02 | NSC | 0.096% | 5.6% | 2364 |
| PFG@2004-01-02 | PFG | 0.077% | 4.4% | 2283 |
| MTB@2004-01-02 | MTB | 0.074% | 4.3% | 2414 |
| CLR@2007-05-15 | CLR | 0.068% | 3.9% | 488 |
| EPAM@2012-02-08 | EPAM | 0.067% | 3.9% | 639 |
| ZMH@2004-01-02 | ZBH | -0.066% | -3.8% | 1839 |
| CME@2004-01-02 | CME | -0.066% | -3.8% | 2185 |
| ROP@2004-01-02 | ROP | 0.062% | 3.6% | 2478 |
| TSS@2004-01-02 |  | 0.061% | 3.6% | 1365 |
| CEY@2004-01-02 | FIS | 0.061% | 3.5% | 2002 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-09 | MTB@2004-01-02 | MTB | 0.01218 | 25.1% | 0.3057% | 1.8% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.00920 | 26.4% | 0.2434% | 1.4% |  |
| 2018-05-01 | COMM@2013-10-25 | COMM | 0.00855 | -27.8% | -0.2378% | -1.4% |  |
| 2021-03-18 | HIG@2004-01-02 | HIG | -0.01265 | 18.7% | -0.2366% | -1.4% |  |
| 2020-08-13 | AZPN@2004-01-02 | AZPN | 0.00782 | 29.1% | 0.2273% | 1.3% |  |
| 2014-04-30 | POM@2004-01-02 | POM | -0.01246 | 17.4% | -0.2171% | -1.3% |  |
| 2019-02-22 | KHC@2015-07-06 | KHC | -0.00721 | -27.5% | 0.1979% | 1.1% |  |
| 2019-11-08 | UBNT@2011-10-14 | UI | -0.00520 | 36.0% | -0.1869% | -1.1% |  |
| 2020-03-19 | HIG@2004-01-02 | HIG | 0.00658 | 27.7% | 0.1823% | 1.1% |  |
| 2019-10-01 | AMTD@2004-01-02 | AMTD | 0.00706 | -25.8% | -0.1818% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.01 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **11,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
