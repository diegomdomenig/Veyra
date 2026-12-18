# r2_in1_buy_scaled__ctr3_z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / (1 + centre)), centre 3 bp, decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 19% / 23% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.60% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.26 |
| residual Sharpe after momentum and reversal | 0.50 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.15 |
| rank IC x 100 | 0.12 | -0.03 |
| IC t-stat | 1.07 | -0.26 |
| P&L t-stat, gross, unsmoothed | 1.31 | 0.83 |
| Sharpe, gross, best-net half-life | 0.56 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.50** | 0.22 | -0.04 | 0.27 |
| unsmoothed (h0) | 0.43 | 0.45 | 0.15 | -0.08 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.14 | 0.25 | 0.03 | -0.06 | 0.09 | 0.45 | 0.07 | 0.30 | 0.05 | -0.33 | -0.37 | -0.38 | -0.38 | 0.24 | 0.41 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.43 | -0.64% | 1.22% | 9.7% |
| 2 | -0.12 | 0.47 | -0.24% | 0.89% | 7.1% |
| 5 | -0.07 | 0.44 | -0.14% | 0.73% | 5.8% |
| 10 | 0.03 | 0.47 | 0.05% | 0.59% | 4.7% |
| 20 | 0.17 | 0.54 | 0.31% | 0.47% | 3.7% |
| 40 | 0.23 | 0.56 | 0.44% | 0.38% | 3.0% |
| 60 | 0.26 | 0.56 | 0.50% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.12 | 0.12 | 0.12 | 0.10 | 0.10 | 0.12 | 0.09 | 0.13 | 0.10 | 0.14 | 0.14 | 0.14 | 0.15 | 0.18 | 0.19 | 0.21 | 0.21 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.81 | 0.45 | 1.12 | 0.26 | 0.81 | 0.45 |
| 2013 | -0.12 | -0.54 | -1.06 | -1.54 | -2.57 | -0.54 | -1.06 |
| 2014 | 0.71 | 1.31 | 0.87 | 0.74 | -0.19 | 1.31 | 0.87 |
| 2015 | 0.66 | 1.16 | 0.86 | 1.40 | 0.64 | 1.16 | 0.86 |
| 2016 | 0.36 | -0.36 | -0.66 | -0.61 | -1.33 | -0.36 | -0.66 |
| 2017 | -0.05 | 0.32 | -0.06 | 1.23 | 0.30 | 0.32 | -0.06 |
| 2018 | -0.31 | 0.58 | 0.25 | 0.19 | -0.66 | 0.58 | 0.25 |
| 2019 | -0.48 | 0.19 | -0.09 | -0.45 | -1.21 | 0.19 | -0.09 |
| 2020 | -0.20 | 1.54 | 1.32 | 1.83 | 1.32 | 1.54 | 1.32 |
| 2021 | 0.47 | -0.11 | -0.45 | -0.48 | -1.20 | -0.11 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: 29% of the gross P&L (19% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.77% against 1.09%).
- Against the market: long side 0.50% a year (Sharpe 0.41), short side 0.60% (Sharpe 0.28; positive = its names lagged the market); long share 45%. Raw: long 8.37%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.29% | 0.28 | 0.31 |
| mid | -0% | -0.00% | -0.00 | 0.32 |
| high | 73% | 0.80% | 0.85 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.127% | 11.7% | 2328 |
| MNK@2013-07-01 | MNK | 0.089% | 8.2% | 1302 |
| ITCI@2014-01-31 | ITCI | 0.075% | 6.9% | 1595 |
| TROX@2012-06-18 | TROX | 0.073% | 6.7% | 1658 |
| MDCO@2004-01-02 |  | 0.068% | 6.3% | 2034 |
| FAST@2004-01-02 | FAST | -0.066% | -6.0% | 2517 |
| ORI@2004-01-02 | ORI | -0.065% | -6.0% | 2517 |
| GME@2004-01-02 | GME | 0.060% | 5.5% | 2285 |
| FFIN@2004-01-02 | FFIN | -0.059% | -5.5% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.055% | -5.1% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00605 | 199.7% | 1.2087% | 11.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00326 | 193.5% | 0.6308% | 5.8% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.00565 | -54.9% | 0.3103% | 2.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00606 | 47.8% | -0.2898% | -2.7% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00421 | -64.1% | 0.2703% | 2.5% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | -0.00687 | 35.7% | -0.2450% | -2.3% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00465 | -50.5% | 0.2345% | 2.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00207 | 112.2% | 0.2325% | 2.1% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00362 | -62.3% | 0.2258% | 2.1% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00443 | -49.8% | -0.2204% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -117% of the gross P&L (26% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.55% against 0.83%).
- Against the market: long side 0.22% a year (Sharpe 0.13), short side 0.62% (Sharpe 0.24; positive = its names lagged the market); long share 26%. Raw: long 8.09%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.27% | 0.23 | 0.30 |
| mid | 55% | 0.45% | 0.31 | 0.32 |
| high | 12% | 0.10% | 0.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.107% | 13.0% | 1302 |
| AVII@2004-01-02 | SRPT | 0.094% | 11.4% | 2328 |
| AAVL@2014-07-31 | ADVM | 0.086% | 10.5% | 650 |
| SGMS@2004-01-02 | SGMS | 0.084% | 10.2% | 2517 |
| LTD@2004-01-02 |  | -0.075% | -9.1% | 2433 |
| MDCO@2004-01-02 |  | 0.075% | 9.1% | 2034 |
| MDCA@2004-01-02 | MDCA | 0.065% | 7.8% | 692 |
| FAST@2004-01-02 | FAST | -0.064% | -7.7% | 2517 |
| REXX@2007-07-25 | REXX | -0.063% | -7.6% | 839 |
| MTDR@2012-02-02 | MTDR | -0.063% | -7.6% | 1992 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00520 | 199.7% | 1.0393% | 12.6% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.01068 | -62.3% | 0.6655% | 8.1% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.01677 | 18.1% | 0.3041% | 3.7% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | -0.01146 | -25.9% | 0.2964% | 3.6% |  |
| 2020-07-29 | LTD@2004-01-02 | LB | -0.00802 | 35.4% | -0.2837% | -3.4% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.00818 | -34.4% | 0.2815% | 3.4% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.00703 | 39.3% | -0.2760% | -3.3% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.00597 | -44.1% | -0.2632% | -3.2% |  |
| 2021-11-04 | RCII@2004-01-02 | RCII | -0.01414 | -18.4% | 0.2602% | 3.2% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | -0.00937 | -27.7% | 0.2599% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.04 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **14,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
