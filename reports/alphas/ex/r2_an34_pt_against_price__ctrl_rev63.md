# r2_an34_pt_against_price__ctrl_rev63

Control: minus the stock's own 63-session log return through t-1 on the main's names (is the book 3-month reversal?).

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 18% / 18% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | 1.70% |
| daily turnover | 9.9% |
| cost-model cost a year | 8.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.62% / -1.48% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.37 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.33 |
| residual Sharpe after momentum and reversal | 0.37 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.31 |
| rank IC x 100 | -0.04 | -0.07 |
| IC t-stat | -0.58 | -0.92 |
| P&L t-stat, gross, unsmoothed | 1.26 | 1.00 |
| Sharpe, gross, best-net half-life | 0.39 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.26 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.37** | -0.32 | 0.37 | 0.06 |
| unsmoothed (h0) | 0.42 | 0.37 | -0.32 | 0.37 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.11 | -0.04 | -0.04 | 0.04 | 0.01 | -0.18 | -0.09 | -0.00 | -0.12 | 0.11 | 0.10 | 0.03 | 0.07 | -0.04 | 0.07 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.42 | 1.03% | 2.18% | 17.3% |
| 2 | 0.21 | 0.39 | 1.70% | 1.25% | 9.9% |
| 5 | 0.16 | 0.30 | 1.27% | 0.92% | 7.3% |
| 10 | 0.07 | 0.19 | 0.54% | 0.74% | 5.8% |
| 20 | 0.05 | 0.16 | 0.37% | 0.58% | 4.6% |
| 40 | 0.02 | 0.13 | 0.11% | 0.51% | 4.1% |
| 60 | 0.01 | 0.12 | 0.06% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.02 | -0.05 | -0.06 | -0.01 | 0.04 | 0.02 | 0.03 | -0.02 | -0.00 | -0.04 | -0.03 | -0.04 | -0.03 | 0.02 | -0.01 | -0.00 | -0.01 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.88 | 1.59 | 1.88 | 1.59 | 1.82 | 1.65 |
| 2013 | -0.32 | -1.84 | -2.28 | -1.84 | -2.28 | -1.66 | -1.92 |
| 2014 | -0.06 | -1.02 | -1.38 | -1.02 | -1.38 | -0.59 | -0.80 |
| 2015 | -0.16 | 1.08 | 0.85 | 1.08 | 0.85 | 1.17 | 1.02 |
| 2016 | 0.04 | -0.30 | -0.52 | -0.30 | -0.52 | -0.26 | -0.40 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.11 | 0.64 | 0.46 | 0.64 | 0.46 | 0.49 | 0.38 |
| 2019 | 0.10 | 1.73 | 1.37 | 1.73 | 1.37 | 1.19 | 0.97 |
| 2020 | 0.12 | 1.52 | 1.19 | 1.52 | 1.19 | 1.18 | 0.98 |
| 2021 | -0.01 | 0.40 | 0.02 | 0.40 | 0.02 | 0.36 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 23% of the gross P&L (18% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 3.12% against 3.35%).
- Against the market: long side 4.01% a year (Sharpe 0.58), short side -0.61% (Sharpe -0.11; positive = its names lagged the market); long share 118%. Raw: long 9.87%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -1.02% | -0.29 | 0.09 |
| mid | 46% | 1.52% | 0.30 | 0.17 |
| high | 85% | 2.85% | 0.53 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | 1.131% | 33.8% | 133 |
| SPLK@2012-04-19 | SPLK | 0.590% | 17.6% | 157 |
| OIS@2004-01-02 | OIS | -0.559% | -16.7% | 31 |
| SYRG@2011-07-27 | SYRG | -0.492% | -14.7% | 42 |
| QSC@2004-01-02 | QCOR | -0.452% | -13.5% | 42 |
| AVII@2004-01-02 | SRPT | 0.416% | 12.4% | 235 |
| GTI@2004-01-02 | GTI | -0.365% | -10.9% | 42 |
| VIR@2019-10-11 | VIR | 0.359% | 10.7% | 124 |
| GIMO@2013-06-12 | GIMO | -0.356% | -10.6% | 41 |
| NTNX@2016-09-30 | NTNX | 0.332% | 9.9% | 361 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-02 | BL@2016-10-28 | BL | 0.15552 | 31.7% | 4.9245% | 14.7% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | 0.10461 | 45.4% | 4.7472% | 14.2% |  |
| 2015-09-21 | TTPH@2013-03-20 | TTPH | 0.28355 | -13.5% | -3.8213% | -11.4% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | 0.07487 | 50.0% | 3.7461% | 11.2% |  |
| 2014-10-17 | ZONA@2004-01-02 | RPRX | 0.08541 | -40.0% | -3.4130% | -10.2% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.05744 | 55.9% | 3.2090% | 9.6% |  |
| 2015-09-18 | TTPH@2013-03-20 | TTPH | 0.17662 | 16.2% | 2.8645% | 8.6% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.04917 | 56.7% | 2.7900% | 8.3% |  |
| 2013-07-31 | QSC@2004-01-02 | QCOR | -0.09708 | 28.4% | -2.7584% | -8.2% |  |
| 2015-09-24 | TTPH@2013-03-20 | TTPH | 0.31578 | -8.6% | -2.7160% | -8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.14 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **92,171**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
