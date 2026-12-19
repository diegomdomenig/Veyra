# r2_ma56_slope_x_bank_slope_beta

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the catalogue's main: B(SLP3) x (c + 0.5 l), ranked within SIC2 60-67 (its 2,520 and 756 windows capped by the look-back rule).

Family MA, catalogue idea MA56; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.49** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.51 / 1.46 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.49 / 1.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 10% / 71% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.20 |
| Sharpe, net, traded one session later | 1.25 |
| Sharpe, net of the cost model ($100M) | 0.82 |
| annual return, net of 5 bps | 3.07% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.11% / 1.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.49 | 1.30 |
| best-gross half-life | 20 | 5 |
| Sharpe, gross, unsmoothed | 1.44 | 1.14 |
| residual Sharpe after momentum and reversal | 1.51 | 1.36 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.27 |
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 1.61 | 1.40 |
| P&L t-stat, gross, unsmoothed | 1.92 | 1.35 |
| Sharpe, gross, best-net half-life | 1.49 | 1.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.20 | 1.08 |
| best-net half-life | 20 | 10 |
| style R² | 0.13 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.49 | **1.51** | 0.03 | -0.07 | 0.02 |
| unsmoothed (h0) | 1.44 | 1.46 | 0.04 | -0.08 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.09 | 0.10 | -0.03 | 0.09 | -0.01 | 0.08 | 0.16 | 0.01 | -0.13 | -0.05 | -0.23 | -0.10 | -0.23 | 0.05 | 0.13 | 1.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.10 | 1.44 | 2.90% | 0.65% | 5.1% |
| 2 | 1.15 | 1.49 | 3.05% | 0.66% | 5.2% |
| 5 | 1.10 | 1.44 | 2.95% | 0.65% | 5.2% |
| 10 | 1.16 | 1.45 | 3.06% | 0.51% | 4.0% |
| 20 | 1.20 | 1.49 | 3.07% | 0.49% | 3.9% |
| 40 | 0.71 | 0.97 | 1.76% | 0.40% | 3.2% |
| 60 | 0.42 | 0.66 | 1.03% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.16 | 0.14 | 0.16 | 0.15 | 0.11 | 0.15 | 0.15 | 0.15 | 0.19 | 0.19 | 0.17 | 0.16 | 0.14 | 0.09 | 0.10 | 0.07 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | 0.69 | 0.44 | 0.39 | 0.13 | 0.69 | 0.44 |
| 2023 | 0.18 | 2.32 | 1.99 | 2.44 | 2.02 | 2.32 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.49

- Top 1% of name-days: 71% of the gross P&L (10% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 3.68% against 3.81%).
- Against the market: long side 2.11% a year (Sharpe 0.35), short side 1.68% (Sharpe 0.26; positive = its names lagged the market); long share 56%. Raw: long 3.10%, short 0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 3.17% | 1.39 | 0.42 |
| mid | 6% | 0.22% | 0.14 | 0.33 |
| high | 11% | 0.43% | 0.30 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIVB@2004-01-02 |  | 0.464% | 12.2% | 314 |
| HMST@2012-02-10 | HMST | 0.439% | 11.5% | 461 |
| LOB@2015-07-23 | LOB | 0.414% | 10.9% | 57 |
| SI@2019-11-07 | SI | -0.411% | -10.8% | 80 |
| SFBS@2014-05-14 | SFBS | 0.339% | 8.9% | 501 |
| SASR@2004-01-02 | SASR | 0.335% | 8.8% | 501 |
| VLY@2004-01-02 | VLY | 0.317% | 8.3% | 501 |
| UPST@2020-12-16 | UPST | 0.302% | 7.9% | 78 |
| FCBP@2004-01-02 |  | 0.258% | 6.8% | 501 |
| AGM@2004-01-02 | AGM | 0.249% | 6.5% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00825 | -60.4% | 0.4985% | 6.6% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00799 | -55.0% | 0.4395% | 5.8% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00680 | 60.9% | -0.4140% | -5.5% |  |
| 2023-11-02 | AGM@2004-01-02 | AGM | 0.08092 | 3.8% | 0.3112% | 4.1% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00551 | 52.2% | 0.2879% | 3.8% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00473 | -57.7% | -0.2728% | -3.6% |  |
| 2022-01-27 | LC@2014-12-11 | LC | 0.00898 | -29.2% | -0.2627% | -3.5% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.00551 | -42.2% | -0.2323% | -3.1% |  |
| 2023-05-01 | VLY@2004-01-02 | VLY | -0.01157 | -19.7% | 0.2281% | 3.0% |  |
| 2022-05-04 | EHTH@2006-10-13 | EHTH | 0.00914 | 24.8% | 0.2271% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.44

- Top 1% of name-days: 51% of the gross P&L (10% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 3.75% against 3.80%).
- Against the market: long side 1.43% a year (Sharpe 0.23), short side 2.33% (Sharpe 0.36; positive = its names lagged the market); long share 38%. Raw: long 2.43%, short 1.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 2.31% | 0.98 | 0.42 |
| mid | 27% | 1.03% | 0.63 | 0.33 |
| high | 12% | 0.45% | 0.31 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | -0.420% | -11.1% | 80 |
| FCBP@2004-01-02 |  | 0.394% | 10.4% | 501 |
| SIVB@2004-01-02 |  | 0.373% | 9.8% | 314 |
| SASR@2004-01-02 | SASR | 0.347% | 9.2% | 501 |
| MNDL@2013-06-12 | APPS | -0.331% | -8.7% | 461 |
| PFSI@2013-05-09 | PFSI | 0.280% | 7.4% | 501 |
| HMST@2012-02-10 | HMST | 0.278% | 7.3% | 461 |
| VBTX@2014-10-09 | VBTX | 0.250% | 6.6% | 501 |
| COWN@2006-07-13 |  | 0.245% | 6.5% | 314 |
| BEN@2004-01-02 | BEN | -0.225% | -5.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00695 | -60.4% | 0.4200% | 5.6% |  |
| 2022-11-10 | MNDL@2013-06-12 | APPS | -0.00659 | 60.9% | -0.4014% | -5.3% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00627 | -57.7% | -0.3621% | -4.8% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00651 | -55.0% | 0.3583% | 4.7% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.00853 | -37.9% | 0.3233% | 4.3% |  |
| 2023-03-09 | SI@2019-11-07 | SI | 0.00661 | -42.2% | -0.2787% | -3.7% |  |
| 2022-01-27 | LC@2014-12-11 | LC | 0.00910 | -29.2% | -0.2660% | -3.5% |  |
| 2023-03-24 | SI@2019-11-07 | SI | 0.00488 | 52.2% | 0.2546% | 3.4% |  |
| 2022-05-04 | EHTH@2006-10-13 | EHTH | 0.00935 | 24.8% | 0.2323% | 3.1% |  |
| 2023-03-20 | NYB@2004-01-02 | NYCB | 0.00678 | 31.7% | 0.2145% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.06 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **5,468**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
