# r2_fc33_accruals_at_filing__xsue

-acc_s minus its cross-sectional OLS fit on the same quarter's eps_sue, each session over names whose 10-Q became usable in the last 63 sessions (accruals beyond the earnings surprise); held 20 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.59 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 23% / -47% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.02% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.51 |
| residual Sharpe after momentum and reversal | 0.59 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.49 |
| rank IC x 100 | 0.24 | 0.26 |
| IC t-stat | 5.05 | 5.21 |
| P&L t-stat, gross, unsmoothed | 1.90 | 1.65 |
| Sharpe, gross, best-net half-life | 0.35 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.59** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.60 | 0.59 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | -0.10 | -0.01 | 0.01 | -0.09 | 0.01 | -0.03 | -0.10 | -0.02 | 0.04 | 0.02 | 0.04 | 0.04 | -0.09 | 0.05 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.60 | -2.19% | 3.59% | 28.5% |
| 2 | -0.65 | 0.37 | -1.54% | 2.16% | 17.1% |
| 5 | -0.57 | 0.25 | -1.08% | 1.32% | 10.5% |
| 10 | -0.47 | 0.30 | -0.66% | 0.83% | 6.6% |
| 20 | -0.36 | 0.26 | -0.49% | 0.59% | 4.7% |
| 40 | -0.19 | 0.33 | -0.27% | 0.48% | 3.8% |
| 60 | -0.12 | 0.35 | -0.18% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.15 | 0.13 | 0.14 | 0.16 | 0.15 | 0.16 | 0.14 | 0.16 | 0.18 | 0.17 | 0.16 | 0.17 | 0.13 | 0.15 | 0.16 | 0.14 | 0.13 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.49 | -0.08 | 1.49 | -0.08 | 1.02 | 0.54 |
| 2013 | 0.18 | 0.73 | -0.61 | 0.73 | -0.61 | 0.79 | 0.08 |
| 2014 | 0.30 | 0.36 | -1.41 | 0.36 | -1.41 | -0.55 | -1.02 |
| 2015 | 0.43 | 0.67 | -0.83 | 0.67 | -0.83 | 0.50 | -0.06 |
| 2016 | 0.39 | 0.94 | -0.52 | 0.94 | -0.52 | 1.16 | 0.59 |
| 2017 | 0.38 | 2.33 | 0.87 | 2.33 | 0.87 | 1.56 | 1.11 |
| 2018 | 0.39 | 1.33 | -0.17 | 1.33 | -0.17 | 1.41 | 0.92 |
| 2019 | 0.29 | 0.76 | -0.91 | 0.76 | -0.91 | 1.25 | 0.70 |
| 2020 | -0.13 | -0.98 | -2.11 | -0.98 | -2.11 | -2.77 | -3.14 |
| 2021 | 0.18 | -0.54 | -1.71 | -0.54 | -1.71 | 1.12 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 21% of the gross P&L (23% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.51% against 1.63%).
- Against the market: long side 0.29% a year (Sharpe 0.11), short side 1.33% (Sharpe 0.48; positive = its names lagged the market); long share 18%. Raw: long 7.70%, short -6.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.11% | 0.61 | 0.28 |
| mid | 8% | 0.13% | 0.07 | 0.29 |
| high | 24% | 0.39% | 0.23 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVM@2004-01-02 | CVM | -0.231% | -14.2% | 166 |
| PAY@2005-04-29 | PAY | 0.194% | 11.9% | 439 |
| ADBE@2004-01-02 | ADBE | 0.180% | 11.0% | 687 |
| MW@2004-01-02 | TLRD | -0.158% | -9.7% | 598 |
| RECN@2004-01-02 | RGP | -0.136% | -8.4% | 614 |
| JOYG@2004-01-02 | JOY | -0.127% | -7.8% | 414 |
| GCO@2004-01-02 | GCO | -0.125% | -7.7% | 712 |
| CODX@2017-07-12 | CODX | -0.125% | -7.7% | 159 |
| EXPR@2010-05-13 | EXPR | -0.122% | -7.5% | 442 |
| ZUMZ@2005-05-06 | ZUMZ | -0.119% | -7.3% | 656 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | MW@2004-01-02 | MW | -0.05566 | 27.8% | -1.5462% | -9.5% |  |
| 2021-01-29 | CVM@2004-01-02 | CVM | -0.03927 | 28.6% | -1.1233% | -6.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00636 | 151.2% | 0.9610% | 5.9% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | -0.03204 | 20.1% | -0.6425% | -4.0% |  |
| 2015-10-09 | SMCI@2007-03-29 | SMCI | -0.03735 | -15.5% | 0.5775% | 3.6% |  |
| 2020-07-15 | HRB@2004-01-02 | HRB | -0.04234 | 12.1% | -0.5132% | -3.2% |  |
| 2018-10-22 | UNFI@2004-01-02 | UNFI | 0.06066 | -8.4% | -0.5123% | -3.2% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02433 | -20.7% | 0.5028% | 3.1% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.02557 | -19.2% | 0.4921% | 3.0% |  |
| 2019-01-22 | REVG@2017-01-27 | REVG | -0.05123 | -9.6% | 0.4893% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.15 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **80,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
