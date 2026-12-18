# r2_ma16_foreign_overnight_gap__k3_small

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__k3`` in half S only (the less liquid half).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.92 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.93 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -2.23 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 10.4% |
| cost-model cost a year | 4.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.65 |
| residual Sharpe after momentum and reversal | 0.92 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.69 |
| rank IC x 100 | 0.16 | 0.15 |
| IC t-stat | 2.87 | 2.44 |
| P&L t-stat, gross, unsmoothed | 2.77 | 2.14 |
| Sharpe, gross, best-net half-life | 0.30 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.92** | -0.00 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.84 | 0.92 | -0.00 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.15 | 0.05 | -0.01 | -0.01 | -0.04 | 0.20 | 0.24 | 0.11 | 0.06 | -0.11 | -0.18 | -0.17 | -0.16 | 0.07 | 0.13 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.93 | 0.84 | -8.98% | 10.22% | 81.1% |
| 2 | -3.06 | 0.53 | -5.69% | 6.43% | 51.0% |
| 5 | -1.72 | 0.75 | -3.27% | 4.43% | 35.1% |
| 10 | -1.16 | 0.63 | -2.21% | 3.17% | 25.2% |
| 20 | -0.79 | 0.52 | -1.51% | 2.25% | 17.9% |
| 40 | -0.62 | 0.34 | -1.20% | 1.60% | 12.7% |
| 60 | -0.51 | 0.30 | -0.99% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.03 | -0.00 | -0.01 | -0.02 | 0.03 | 0.07 | 0.11 | 0.13 | 0.02 | 0.09 | -0.05 | -0.06 | -0.01 | -0.03 | -0.07 | -0.02 | -0.03 | 0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.65 | -7.43 | 0.65 | -7.43 | -0.55 | -1.48 |
| 2013 | 0.11 | 0.32 | -8.35 | 0.32 | -8.35 | 0.37 | -0.62 |
| 2014 | 0.32 | 1.79 | -5.90 | 1.79 | -5.90 | 1.05 | -0.00 |
| 2015 | -0.01 | -0.49 | -7.29 | -0.49 | -7.29 | 1.76 | 0.95 |
| 2016 | -0.12 | -1.59 | -7.32 | -1.59 | -7.32 | -2.05 | -3.14 |
| 2017 | 0.19 | 1.42 | -5.35 | 1.42 | -5.35 | -1.89 | -3.14 |
| 2018 | 0.29 | 2.19 | -4.58 | 2.19 | -4.58 | 1.07 | 0.13 |
| 2019 | 0.32 | 1.79 | -4.02 | 1.79 | -4.02 | -1.10 | -2.42 |
| 2020 | 0.40 | 1.08 | -2.10 | 1.08 | -2.10 | 1.64 | 1.18 |
| 2021 | -0.01 | 1.50 | -4.07 | 1.50 | -4.07 | 0.93 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 20% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 1.55% against 1.50%).
- Against the market: long side 1.66% a year (Sharpe 0.72), short side -0.16% (Sharpe -0.07; positive = its names lagged the market); long share 111%. Raw: long 9.54%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.50% | 0.36 | 0.66 |
| mid | 66% | 0.99% | 0.97 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOE@2004-01-02 | FOE | 0.056% | 3.8% | 2309 |
| ZUMZ@2005-05-06 | ZUMZ | 0.056% | 3.7% | 2450 |
| BZH@2004-01-02 | BZH | -0.053% | -3.6% | 1992 |
| CVI@2007-10-23 | CVI | 0.053% | 3.5% | 2157 |
| CIR@2004-01-02 | CIR | 0.053% | 3.5% | 2454 |
| UNT@2004-01-02 | UNT | -0.049% | -3.3% | 1929 |
| MGNX@2013-10-10 | MGNX | 0.047% | 3.2% | 1332 |
| CAND@2004-01-02 | ICON | 0.046% | 3.1% | 1177 |
| HBHC@2004-01-02 | HWC | 0.045% | 3.0% | 2368 |
| SGMO@2004-01-02 | SGMO | 0.045% | 3.0% | 1674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00250 | 171.6% | -0.4298% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00210 | 172.2% | 0.3617% | 2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 230.9% | 0.2930% | 2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00211 | 119.6% | 0.2529% | 1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00202 | 120.1% | -0.2432% | -1.6% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00334 | 69.6% | -0.2324% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00116 | 170.8% | -0.1982% | -1.3% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00204 | 95.9% | 0.1956% | 1.3% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | -0.00339 | 55.2% | -0.1869% | -1.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00206 | 89.7% | 0.1844% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.24 | -4.58 |

## Trials

Trials in this window, every evaluation counted: **34,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
