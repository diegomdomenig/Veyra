# r2_ma56_slope_x_bank_slope_beta__imp63

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): under-reaction form over 63 sessions.

Family MA, catalogue idea MA56; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.77** |
| Sharpe, gross, unsmoothed | 1.42 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.81 / 1.43 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.79 / 1.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 10% / 30% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.47 |
| Sharpe, net, traded one session later | 1.37 |
| Sharpe, net of the cost model ($100M) | 0.95 |
| annual return, net of 5 bps | 3.90% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.91% / 2.77% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.77 | 1.63 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.42 | 1.41 |
| residual Sharpe after momentum and reversal | 1.81 | 1.72 |
| Sharpe, gross, returns clipped at ±30% | 1.79 | 1.59 |
| rank IC x 100 | 0.14 | 0.14 |
| IC t-stat | 1.43 | 1.23 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.70 |
| Sharpe, gross, best-net half-life | 1.77 | 1.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.47 | 1.40 |
| best-net half-life | 5 | 5 |
| style R² | 0.13 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.77 | **1.81** | 0.00 | -0.08 | 0.02 |
| unsmoothed (h0) | 1.42 | 1.43 | 0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | 0.11 | -0.06 | 0.13 | -0.02 | 0.04 | 0.19 | -0.01 | -0.12 | 0.07 | -0.12 | -0.07 | -0.15 | 0.00 | 0.13 | 1.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.74 | 1.42 | 1.97% | 1.54% | 12.2% |
| 2 | 1.17 | 1.62 | 3.15% | 0.93% | 7.4% |
| 5 | 1.47 | 1.77 | 3.90% | 0.54% | 4.3% |
| 10 | 1.28 | 1.57 | 3.33% | 0.52% | 4.1% |
| 20 | 1.12 | 1.38 | 2.86% | 0.42% | 3.3% |
| 40 | 1.36 | 1.62 | 3.30% | 0.40% | 3.2% |
| 60 | 1.13 | 1.40 | 2.73% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.07 | 0.08 | 0.16 | 0.20 | 0.18 | 0.16 | 0.18 | 0.16 | 0.19 | 0.17 | 0.18 | 0.15 | 0.23 | 0.18 | 0.12 | 0.14 | 0.04 | 0.03 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | 0.37 | 0.10 | 0.36 | -0.48 | 0.37 | 0.10 |
| 2023 | 0.17 | 3.05 | 2.72 | 2.37 | 1.82 | 3.05 | 2.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.77

- Top 1% of name-days: 73% of the gross P&L (10% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 1.79 (return a year 4.53% against 4.69%).
- Against the market: long side 1.91% a year (Sharpe 0.31), short side 2.77% (Sharpe 0.43; positive = its names lagged the market); long share 41%. Raw: long 2.87%, short 1.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 3.33% | 1.44 | 0.42 |
| mid | 17% | 0.78% | 0.49 | 0.33 |
| high | 13% | 0.59% | 0.38 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFBS@2014-05-14 | SFBS | 0.485% | 10.3% | 501 |
| MNDL@2013-06-12 | APPS | -0.430% | -9.2% | 461 |
| SI@2019-11-07 | SI | -0.382% | -8.1% | 80 |
| SIVB@2004-01-02 |  | 0.376% | 8.0% | 314 |
| FCBP@2004-01-02 |  | 0.356% | 7.6% | 501 |
| HMST@2012-02-10 | HMST | 0.345% | 7.4% | 461 |
| PFSI@2013-05-09 | PFSI | 0.338% | 7.2% | 501 |
| VLY@2004-01-02 | VLY | 0.321% | 6.9% | 501 |
| BOH@2004-01-02 | BOH | -0.319% | -6.8% | 501 |
| SASR@2004-01-02 | SASR | 0.317% | 6.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-24 | SI@2019-11-07 | SI | 0.01060 | 52.2% | 0.5534% | 5.9% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00698 | -60.4% | 0.4219% | 4.5% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00683 | 60.9% | -0.4163% | -4.5% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00683 | -55.0% | 0.3759% | 4.0% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00545 | -57.7% | -0.3145% | -3.4% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.00743 | -37.9% | 0.2818% | 3.0% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.00657 | -42.2% | -0.2768% | -3.0% |  |
| 2022-01-27 | LC@2014-12-11 | LC | 0.00899 | -29.2% | -0.2630% | -2.8% |  |
| 2022-05-04 | EHTH@2006-10-13 | EHTH | 0.00918 | 24.8% | 0.2281% | 2.4% |  |
| 2023-03-20 | NYB@2004-01-02 | NYCB | 0.00670 | 31.7% | 0.2119% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.42

- Top 1% of name-days: 74% of the gross P&L (10% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 1.44 (return a year 3.63% against 3.76%).
- Against the market: long side 1.31% a year (Sharpe 0.21), short side 2.43% (Sharpe 0.37; positive = its names lagged the market); long share 35%. Raw: long 2.27%, short 1.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 2.89% | 1.24 | 0.42 |
| mid | 15% | 0.57% | 0.36 | 0.33 |
| high | 8% | 0.30% | 0.19 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.546% | -14.5% | 80 |
| BOH@2004-01-02 | BOH | -0.492% | -13.1% | 501 |
| VLY@2004-01-02 | VLY | 0.483% | 12.8% | 501 |
| MNDL@2013-06-12 | APPS | -0.422% | -11.2% | 461 |
| FCBP@2004-01-02 |  | 0.415% | 11.1% | 484 |
| SIVB@2004-01-02 |  | 0.408% | 10.9% | 300 |
| SASR@2004-01-02 | SASR | 0.381% | 10.1% | 501 |
| PNFP@2004-01-02 | PNFP | 0.356% | 9.5% | 501 |
| FBK@2016-09-16 | FBK | 0.341% | 9.1% | 477 |
| KEY@2004-01-02 | KEY | -0.321% | -8.6% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-24 | SI@2019-11-07 | SI | 0.01183 | 52.2% | 0.6178% | 8.3% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00735 | -60.4% | 0.4438% | 5.9% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00678 | -55.0% | 0.3730% | 5.0% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00635 | -57.7% | -0.3667% | -4.9% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.00807 | -42.2% | -0.3403% | -4.6% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.00848 | -37.9% | 0.3213% | 4.3% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00526 | 60.9% | -0.3205% | -4.3% |  |
| 2022-01-27 | LC@2014-12-11 | LC | 0.00825 | -29.2% | -0.2414% | -3.2% |  |
| 2022-05-04 | EHTH@2006-10-13 | EHTH | 0.00902 | 24.8% | 0.2240% | 3.0% |  |
| 2023-03-20 | NYB@2004-01-02 | NYCB | 0.00670 | 31.7% | 0.2122% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.07 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **5,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
