# r2_ea24_surp_carry_next_window__pre_z

EA24: the latest release's SZ (own scale) held from X - 10 to X - 2 only (X: the next fiscal quarter's release date a year earlier + 364 days), ended by any release; the run-up before the expected date; z-scored.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -12% / 16% / 16% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.80 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.80 |
| residual Sharpe after momentum and reversal | 0.55 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.76 |
| rank IC x 100 | -0.03 | 0.11 |
| IC t-stat | -0.52 | 1.80 |
| P&L t-stat, gross, unsmoothed | 0.96 | 2.62 |
| Sharpe, gross, best-net half-life | 0.57 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.55** | 0.14 | -0.05 | 0.16 |
| unsmoothed (h0) | 0.30 | 0.30 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | -0.09 | 0.05 | -0.02 | -0.04 | 0.34 | 0.11 | 0.11 | 0.08 | -0.20 | -0.17 | -0.03 | -0.10 | 0.14 | 0.18 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.30 | -3.76% | 5.09% | 40.4% |
| 2 | -0.48 | 0.03 | -2.75% | 2.73% | 21.7% |
| 5 | -0.57 | -0.02 | -1.69% | 1.44% | 11.4% |
| 10 | -0.35 | 0.23 | -0.65% | 0.88% | 7.0% |
| 20 | -0.11 | 0.38 | -0.19% | 0.62% | 4.9% |
| 40 | 0.10 | 0.51 | 0.15% | 0.46% | 3.7% |
| 60 | 0.18 | 0.57 | 0.29% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.03 | 0.01 | 0.02 | 0.01 | 0.02 | -0.01 | -0.04 | -0.09 | -0.03 | -0.06 | 0.02 | 0.04 | 0.02 | -0.01 | 0.03 | 0.07 | 0.16 | 0.14 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.22 | -0.73 | -0.97 | 0.76 | 0.02 | -0.73 | -0.97 |
| 2014 | -0.03 | 0.76 | 0.19 | 1.30 | -0.13 | 0.76 | 0.19 |
| 2015 | 0.03 | 1.76 | 1.33 | 0.50 | -0.62 | 1.76 | 1.33 |
| 2016 | 0.00 | -1.47 | -1.87 | 0.03 | -1.31 | -1.47 | -1.87 |
| 2017 | 0.10 | 1.15 | 0.73 | 0.58 | -0.72 | 1.15 | 0.73 |
| 2018 | -0.22 | 1.13 | 0.66 | 0.45 | -0.64 | 1.13 | 0.66 |
| 2019 | -0.34 | -0.33 | -0.80 | -0.62 | -1.77 | -0.33 | -0.80 |
| 2020 | 0.03 | 1.05 | 0.66 | 0.57 | -0.32 | 1.05 | 0.66 |
| 2021 | 0.27 | 2.15 | 1.78 | -0.25 | -1.19 | 2.15 | 1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: -12% of the gross P&L (16% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.83% against 0.90%).
- Against the market: long side 1.11% a year (Sharpe 1.04), short side -0.21% (Sharpe -0.16; positive = its names lagged the market); long share 124%. Raw: long 7.00%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.67% | 0.68 | 0.27 |
| mid | 41% | 0.37% | 0.38 | 0.28 |
| high | -15% | -0.14% | -0.17 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RHAT@2004-01-02 |  | -0.111% | -12.3% | 1481 |
| TIBX@2004-01-02 |  | 0.103% | 11.4% | 329 |
| CPE@2004-01-02 | CPE | 0.082% | 9.0% | 1405 |
| STMP@2004-01-02 |  | 0.078% | 8.6% | 2029 |
| GPN@2004-01-02 | GPN | -0.074% | -8.2% | 2091 |
| AGEN@2004-01-02 | AGEN | 0.056% | 6.2% | 74 |
| ESPR@2013-06-26 | ESPR | 0.054% | 6.0% | 1731 |
| RLGY@2012-10-11 | RLGY | 0.049% | 5.4% | 1477 |
| LPSN@2004-01-02 | LPSN | -0.045% | -5.0% | 2063 |
| KBH@2004-01-02 | KBH | -0.043% | -4.7% | 2091 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-24 | RHAT@2004-01-02 | RHT | 0.08177 | -11.7% | -0.9578% | -10.6% |  |
| 2013-09-18 | PKE@2004-01-02 | PKE | -0.12807 | 5.2% | -0.6680% | -7.4% |  |
| 2013-09-18 | KBH@2004-01-02 | KBH | -0.07989 | 8.2% | -0.6569% | -7.3% |  |
| 2013-09-18 | LEN@2004-01-02 | LEN | 0.07989 | 6.5% | 0.5221% | 5.8% |  |
| 2013-10-02 | GPN@2004-01-02 | GPN | -0.04511 | 11.4% | -0.5152% | -5.7% |  |
| 2013-10-01 | TIBX@2004-01-02 | TIBX | 0.12401 | 3.8% | 0.4701% | 5.2% |  |
| 2013-09-26 | TIBX@2004-01-02 | TIBX | 0.14539 | 2.6% | 0.3740% | 4.2% |  |
| 2013-09-24 | KBH@2004-01-02 | KBH | -0.07978 | 4.3% | -0.3420% | -3.8% |  |
| 2013-09-24 | LEN@2004-01-02 | LEN | 0.07978 | 4.3% | 0.3395% | 3.8% |  |
| 2013-09-19 | TIBX@2004-01-02 | TIBX | 0.12176 | 2.6% | 0.3217% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 126% of the gross P&L (32% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.28% against 1.52%).
- Against the market: long side 1.08% a year (Sharpe 0.25), short side 0.47% (Sharpe 0.10; positive = its names lagged the market); long share 69%. Raw: long 5.62%, short -4.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.45% | 0.12 | 0.24 |
| mid | 68% | 1.03% | 0.26 | 0.23 |
| high | 2% | 0.04% | 0.01 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CUDA@2013-11-06 | CUDA | 0.476% | 31.4% | 41 |
| PLAY@2014-10-10 | PLAY | 0.434% | 28.6% | 82 |
| REVG@2017-01-27 | REVG | 0.370% | 24.4% | 52 |
| CONN@2004-01-02 | CONN | -0.355% | -23.4% | 202 |
| DLTH@2015-11-20 | DLTH | 0.330% | 21.7% | 88 |
| HIBB@2004-01-02 | HIBB | -0.328% | -21.6% | 269 |
| OSTK@2004-01-02 | OSTK | 0.321% | 21.2% | 133 |
| SAIC@2013-09-30 | SAIC | -0.319% | -21.0% | 215 |
| HOME@2016-08-04 | HOME | -0.312% | -20.5% | 78 |
| LEN@2004-01-02 | LEN | -0.296% | -19.5% | 90 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-30 | CUDA@2013-11-06 | CUDA | -0.09567 | -33.8% | 3.2376% | 21.4% |  |
| 2018-05-31 | CMN@2004-01-02 | CMD | -0.15372 | -15.9% | 2.4507% | 16.2% |  |
| 2020-03-24 | SAIC@2013-09-30 | SAIC | -0.12711 | 18.7% | -2.3820% | -15.7% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | -0.05720 | -41.1% | 2.3513% | 15.5% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | -0.05161 | 37.8% | -1.9529% | -12.9% |  |
| 2021-03-04 | GPAC@2015-10-29 | PRPL | -0.05984 | -32.6% | 1.9501% | 12.9% |  |
| 2020-09-23 | SFIX@2017-11-17 | SFIX | -0.12564 | -15.5% | 1.9498% | 12.9% |  |
| 2020-03-18 | HIBB@2004-01-02 | HIBB | 0.06421 | -29.7% | -1.9053% | -12.6% |  |
| 2017-06-02 | LULU@2007-07-30 | LULU | 0.15463 | 11.5% | 1.7856% | 11.8% |  |
| 2016-12-06 | FRAN@2011-07-22 | FRAN | 0.06185 | 28.8% | 1.7790% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.03 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **62,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
