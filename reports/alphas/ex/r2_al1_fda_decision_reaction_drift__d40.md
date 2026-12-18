# r2_al1_fda_decision_reaction_drift__d40

AL1: FDA material approvals and complete response letters, signed by the two-day industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 without a live event; x decayed over 40 sessions (variant c).

Family AL, catalogue idea AL1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.12 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.11 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 104% / 33% / 241% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0670 / -1.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 7% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.16 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.30 | -0.37 |
| residual Sharpe after momentum and reversal | 0.12 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.12 |
| rank IC x 100 | 0.48 | -0.34 |
| IC t-stat | 1.42 | -0.77 |
| P&L t-stat, gross, unsmoothed | -0.93 | -1.19 |
| Sharpe, gross, best-net half-life | 0.15 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.09 |
| best-net half-life | 60 | 20 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.15 | **0.12** | 0.05 | 0.05 | 0.00 |
| unsmoothed (h0) | -0.30 | -0.34 | 0.08 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.06 | 0.05 | -0.03 | -0.04 | 0.05 | -0.00 | 0.01 | 0.03 | -0.00 | -0.01 | 0.04 | 0.00 | 0.01 | 0.01 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.30 | -3.50% | 1.23% | 9.8% |
| 2 | -0.43 | -0.26 | -2.94% | 0.97% | 7.7% |
| 5 | -0.26 | -0.10 | -1.72% | 0.83% | 6.6% |
| 10 | -0.27 | -0.13 | -1.86% | 0.72% | 5.7% |
| 20 | 0.03 | 0.15 | 0.25% | 0.63% | 5.0% |
| 40 | 0.04 | 0.15 | 0.25% | 0.56% | 4.5% |
| 60 | 0.04 | 0.15 | 0.32% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.57 | 0.34 | 0.38 | 0.66 | 0.61 | 0.58 | 0.61 | 0.65 | 0.70 | 0.94 | 0.86 | 0.84 | 0.77 | 0.87 | 0.72 | 0.74 | 0.76 | 0.51 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 5.13 | 1.42 | 1.34 | 1.62 | 1.47 | 0.97 | 0.87 |
| 2013 | -0.68 | -0.42 | -0.55 | -0.18 | -0.40 | 0.05 | -0.02 |
| 2014 | -0.47 | -0.26 | -0.41 | -0.38 | -0.64 | -0.61 | -0.77 |
| 2015 | 1.29 | 0.27 | 0.15 | 0.51 | 0.25 | 0.57 | 0.44 |
| 2016 | 2.29 | 0.66 | 0.54 | 0.43 | 0.21 | 0.65 | 0.55 |
| 2017 | 0.75 | -0.62 | -0.75 | -0.60 | -0.81 | -0.46 | -0.59 |
| 2018 | 0.30 | -1.56 | -1.69 | -1.66 | -1.87 | -1.21 | -1.33 |
| 2019 | -0.64 | -0.10 | -0.24 | 0.74 | 0.48 | -1.05 | -1.15 |
| 2020 | -0.38 | 0.87 | 0.75 | -0.52 | -0.70 | 1.53 | 1.43 |
| 2021 | -0.33 | 0.30 | 0.18 | -1.77 | -1.98 | 0.58 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.15

- Top 1% of name-days: 104% of the gross P&L (33% of the absolute contributions); top 10 names: 241%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.73% against 1.11%).
- Against the market: long side 0.64% a year (Sharpe 0.08), short side 0.46% (Sharpe 0.06; positive = its names lagged the market); long share 58%. Raw: long 7.91%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.52% | 0.15 | 0.13 |
| mid | -80% | -0.90% | -0.19 | 0.18 |
| high | 133% | 1.49% | 0.25 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 1.200% | 107.7% | 1986 |
| REGN@2004-01-02 | REGN | 0.900% | 80.7% | 2327 |
| VRTX@2004-01-02 | VRTX | 0.832% | 74.7% | 2327 |
| LLY@2004-01-02 | LLY | 0.729% | 65.4% | 2327 |
| AVII@2004-01-02 | SRPT | -0.703% | -63.0% | 2155 |
| VNDA@2006-04-12 | VNDA | 0.614% | 55.1% | 2039 |
| EXEL@2004-01-02 | EXEL | 0.573% | 51.4% | 1622 |
| EGRX@2014-02-12 | EGRX | -0.553% | -49.6% | 1680 |
| BAX@2004-01-02 | BAX | -0.468% | -42.0% | 2327 |
| PGNX@2004-01-02 | PGNX | -0.443% | -39.8% | 690 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.14546 | 55.4% | 8.0525% | 72.3% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.10883 | -44.4% | -4.8352% | -43.4% |  |
| 2021-12-08 | RDUS@2014-06-06 | RDUS | -0.06598 | -44.3% | 2.9226% | 26.3% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.15370 | -17.2% | 2.6485% | 23.8% |  |
| 2020-03-17 | EPZM@2013-05-31 | EPZM | -0.12156 | 20.6% | -2.5001% | -22.5% |  |
| 2020-11-04 | LLY@2004-01-02 | LLY | 0.15559 | 13.4% | 2.0918% | 18.8% |  |
| 2016-08-25 | VNDA@2006-04-12 | VNDA | 0.09699 | 20.6% | 1.9976% | 17.9% |  |
| 2015-03-11 | IPXL@2004-01-02 | IPXL | 0.18219 | 9.8% | 1.7859% | 16.0% |  |
| 2018-07-06 | BIIB@2004-01-02 | BIIB | -0.09047 | 19.6% | -1.7763% | -16.0% |  |
| 2016-04-29 | GILD@2004-01-02 | GILD | -0.19382 | -9.1% | 1.7564% | 15.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.30

- Top 1% of name-days: 103% of the gross P&L (38% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -1.81% against -2.08%).
- Against the market: long side -0.42% a year (Sharpe -0.06), short side -1.66% (Sharpe -0.22; positive = its names lagged the market); long share 20%. Raw: long 6.07%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | 0.17% | 0.04 | 0.11 |
| mid | 117% | -2.42% | -0.52 | 0.14 |
| high | -8% | 0.18% | 0.04 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDUS@2014-06-06 | RDUS | -0.737% | 35.5% | 1494 |
| EGRX@2014-02-12 | EGRX | -0.577% | 27.8% | 1514 |
| AMGN@2004-01-02 | AMGN | -0.540% | 26.0% | 1886 |
| REGN@2004-01-02 | REGN | 0.538% | -25.9% | 1886 |
| VRX@2004-01-02 | BHC | -0.489% | 23.5% | 1886 |
| HRTX@2014-01-23 | HRTX | -0.405% | 19.5% | 1480 |
| ALXN@2004-01-02 |  | -0.377% | 18.1% | 1780 |
| JAZZ@2007-06-01 | JAZZ | 0.345% | -16.6% | 1886 |
| CHRS@2014-11-06 | CHRS | 0.334% | -16.1% | 1375 |
| ABBVw@2012-12-10 | ABBV | 0.314% | -15.1% | 1727 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-19 | SUPN@2012-05-01 | SUPN | -0.13273 | -23.4% | 3.1010% | -14.9% |  |
| 2018-09-13 | PGNX@2004-01-02 | PGNX | 0.14269 | -17.9% | -2.5508% | 12.3% |  |
| 2016-01-28 | EGRX@2014-02-12 | EGRX | 0.19489 | 12.2% | 2.3862% | -11.5% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.15532 | 13.7% | 2.1254% | -10.2% |  |
| 2017-03-14 | AMPH@2014-06-25 | AMPH | -0.12160 | -17.2% | 2.0954% | -10.1% |  |
| 2018-03-22 | ABBVw@2012-12-10 | ABBV | 0.15469 | -12.8% | -1.9741% | 9.5% |  |
| 2018-07-06 | BIIB@2004-01-02 | BIIB | -0.10011 | 19.6% | -1.9656% | 9.5% |  |
| 2018-10-30 | INSM@2004-01-02 | INSM | -0.24313 | -8.1% | 1.9623% | -9.5% |  |
| 2016-02-08 | EGRX@2014-02-12 | EGRX | 0.19875 | -9.8% | -1.9418% | 9.4% |  |
| 2020-02-24 | EPZM@2013-05-31 | EPZM | -0.14542 | -13.0% | 1.8937% | -9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.12 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **17,264**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
