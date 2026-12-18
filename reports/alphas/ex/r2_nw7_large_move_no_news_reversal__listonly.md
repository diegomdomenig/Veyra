# r2_nw7_large_move_no_news_reversal__listonly

As main where the only coverage of k is a LIST article (movers list or 6+ tickers; variant b).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.78** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.70 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.80 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 42% / 25% / 52% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 3.41% |
| daily turnover | 3.9% |
| cost-model cost a year | 3.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.38% / 4.36% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.69 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.11 | 0.01 |
| residual Sharpe after momentum and reversal | 0.70 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.71 |
| rank IC x 100 | 0.00 | -0.01 |
| IC t-stat | 0.02 | -0.10 |
| P&L t-stat, gross, unsmoothed | -0.32 | 0.04 |
| Sharpe, gross, best-net half-life | 0.78 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.60 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.78 | **0.70** | -0.06 | 0.18 | 0.02 |
| unsmoothed (h0) | -0.11 | -0.28 | -0.04 | 0.36 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.07 | -0.02 | -0.03 | 0.02 | 0.01 | -0.03 | -0.12 | 0.05 | -0.06 | 0.02 | 0.05 | 0.04 | 0.04 | -0.02 | 0.03 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.11 | -2.52% | 1.77% | 14.1% |
| 2 | 0.08 | 0.26 | 0.48% | 1.06% | 8.4% |
| 5 | 0.10 | 0.25 | 0.59% | 0.83% | 6.6% |
| 10 | 0.44 | 0.57 | 2.47% | 0.65% | 5.1% |
| 20 | 0.66 | 0.78 | 3.41% | 0.50% | 3.9% |
| 40 | 0.38 | 0.45 | 3.21% | 0.49% | 3.9% |
| 60 | 0.01 | 0.17 | 0.05% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.09 | 0.16 | 0.23 | 0.08 | 0.19 | 0.17 | 0.08 | 0.02 | 0.12 | 0.21 | 0.08 | 0.06 | 0.12 | 0.22 | 0.30 | 0.20 | 0.26 | 0.16 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | -0.55 | -0.63 | -0.27 | -0.49 | -0.55 | -0.63 |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 1.02 | -0.08 | -0.15 | -0.25 | -0.40 | -0.08 | -0.15 |
| 2015 | 0.15 | 1.28 | 1.18 | -0.10 | -0.37 | 1.28 | 1.18 |
| 2016 | -0.71 | 0.98 | 0.85 | -1.87 | -2.15 | 0.98 | 0.85 |
| 2017 | -0.21 | 1.14 | 0.96 | -1.53 | -1.94 | 1.14 | 0.96 |
| 2018 | 0.31 | -0.32 | -0.49 | 1.45 | 1.00 | -0.32 | -0.49 |
| 2019 | 0.19 | 1.69 | 1.58 | 0.17 | -0.13 | 1.69 | 1.58 |
| 2020 | 0.28 | 1.56 | 1.42 | 1.19 | 0.86 | 1.56 | 1.42 |
| 2021 | -0.23 | 0.83 | 0.65 | -0.76 | -1.19 | 0.83 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.78

- Top 1% of name-days: 42% of the gross P&L (25% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 4.07% against 4.03%).
- Against the market: long side -0.38% a year (Sharpe -0.09), short side 4.36% (Sharpe 1.02; positive = its names lagged the market); long share -9%. Raw: long 4.74%, short -0.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 1.02% | 0.38 | 0.14 |
| mid | 68% | 2.75% | 0.73 | 0.19 |
| high | 6% | 0.26% | 0.11 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.753% | 18.7% | 459 |
| HUN@2005-02-11 | HUN | 0.499% | 12.4% | 394 |
| JOYG@2004-01-02 | JOY | 0.442% | 11.0% | 111 |
| BHVN@2017-05-04 | BHVN | 0.439% | 10.9% | 547 |
| GDP@2004-01-02 | GDP | 0.413% | 10.2% | 92 |
| CLVS@2011-11-16 | CLVS | -0.409% | -10.2% | 215 |
| BTE@2006-03-27 | BTE | -0.357% | -8.9% | 71 |
| FSLY@2019-05-17 | FSLY | 0.333% | 8.3% | 308 |
| NVRO@2014-11-06 | NVRO | 0.218% | 5.4% | 350 |
| NLNK@2011-11-11 | NLNK | -0.215% | -5.3% | 96 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-18 | BHVN@2017-05-04 | BHVN | -0.12489 | -23.6% | 2.9480% | 7.3% |  |
| 2014-11-28 | GDP@2004-01-02 | GDP | -0.06901 | -34.2% | 2.3630% | 5.9% |  |
| 2020-11-09 | ICPT@2012-10-11 | ICPT | 0.09694 | 23.8% | 2.3038% | 5.7% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | -0.05851 | 38.2% | -2.2337% | -5.5% |  |
| 2012-01-06 | RFMD@2004-01-02 | RFMD | 0.10535 | -19.5% | -2.0547% | -5.1% |  |
| 2020-10-15 | FSLY@2019-05-17 | FSLY | -0.07486 | -27.2% | 2.0347% | 5.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01836 | 109.7% | 2.0142% | 5.0% |  |
| 2016-08-10 | NVAX@2004-01-02 | NVAX | -0.18846 | -9.8% | 1.8423% | 4.6% |  |
| 2015-12-23 | BCEI@2011-12-15 | BCEI | -0.06547 | 28.0% | -1.8327% | -4.6% |  |
| 2016-08-23 | CLVS@2011-11-16 | CLVS | -0.06663 | 27.2% | -1.8150% | -4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 280% of the gross P&L (18% of the absolute contributions); top 10 names: 121%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.24% against -0.69%).
- Against the market: long side -2.80% a year (Sharpe -0.58), short side 2.09% (Sharpe 0.44; positive = its names lagged the market); long share 391%. Raw: long -2.06%, short 1.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | -0.32% | -0.08 | 0.06 |
| mid | -88% | 0.61% | 0.15 | 0.07 |
| high | 141% | -0.98% | -0.31 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDIT@2016-02-03 | EDIT | -0.535% | 77.3% | 28 |
| WVE@2015-11-11 | WVE | -0.343% | 49.6% | 4 |
| RETA@2016-05-26 | RETA | -0.318% | 46.0% | 23 |
| CRC@2014-12-01 | CRC | 0.310% | -44.7% | 49 |
| CRON@2018-02-27 | CRON | 0.309% | -44.7% | 24 |
| LGND@2004-01-02 | LGND | -0.304% | 43.8% | 39 |
| BHVN@2017-05-04 | BHVN | 0.298% | -43.0% | 25 |
| FSLY@2019-05-17 | FSLY | 0.278% | -40.2% | 16 |
| CLB@2004-01-02 | CLB | -0.272% | 39.2% | 16 |
| ESV@2004-01-02 | ESV | -0.261% | 37.8% | 4 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-09 | RETA@2016-05-26 | RETA | 0.05333 | -46.5% | -2.4805% | 35.9% |  |
| 2020-12-21 | EDIT@2016-02-03 | EDIT | -0.08172 | 29.9% | -2.4423% | 35.3% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.06230 | -35.8% | 2.2313% | -32.3% |  |
| 2020-12-10 | EDIT@2016-02-03 | EDIT | -0.06928 | 32.1% | -2.2270% | 32.2% |  |
| 2021-03-30 | WVE@2015-11-11 | WVE | 0.13756 | -15.9% | -2.1924% | 31.7% |  |
| 2019-08-01 | EGOV@2004-01-02 | EGOV | -0.08723 | 24.8% | -2.1591% | 31.2% |  |
| 2012-01-09 | THRX@2004-10-05 | THRX | 0.11416 | -18.9% | -2.1532% | 31.1% |  |
| 2020-11-09 | HA@2004-01-02 | HA | 0.04169 | 50.8% | 2.1192% | -30.7% |  |
| 2020-10-15 | FSLY@2019-05-17 | FSLY | -0.07485 | -27.2% | 2.0345% | -29.4% |  |
| 2021-01-27 | AXK@2004-01-02 | AXDX | -0.07923 | 25.0% | -1.9775% | 28.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.26 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **52,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
