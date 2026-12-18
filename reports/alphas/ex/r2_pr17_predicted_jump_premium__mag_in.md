# r2_pr17_predicted_jump_premium__mag_in

Among predicted-event names only: the mean |e| / iv_63 of matched events.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.69** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.69 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.64 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 26% / 9% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 6.2% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.53 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.19 | -0.03 |
| residual Sharpe after momentum and reversal | 0.69 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.46 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.49 | 0.20 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.10 |
| Sharpe, gross, best-net half-life | 0.65 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.04 |
| best-net half-life | 20 | 40 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.69 | **0.69** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.19 | -0.14 | -0.06 | -0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | -0.08 | -0.04 | 0.06 | -0.15 | -0.02 | -0.04 | -0.03 | 0.04 | 0.00 | 0.01 | 0.09 | -0.04 | -0.06 | 0.04 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | -0.19 | -8.84% | 7.31% | 58.0% |
| 2 | -0.38 | 0.41 | -1.94% | 3.75% | 29.8% |
| 5 | -0.12 | 0.61 | -0.39% | 2.13% | 16.9% |
| 10 | -0.00 | 0.69 | -0.00% | 1.26% | 10.0% |
| 20 | 0.05 | 0.65 | 0.09% | 0.78% | 6.2% |
| 40 | 0.03 | 0.54 | 0.05% | 0.53% | 4.2% |
| 60 | 0.01 | 0.47 | 0.01% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.11 | 0.07 | 0.12 | 0.10 | 0.14 | 0.10 | 0.03 | 0.04 | 0.06 | 0.09 | 0.04 | 0.11 | 0.03 | 0.05 | -0.00 | -0.06 | -0.05 | -0.06 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 2.24 | 1.50 | 1.25 | 0.03 | 1.48 | 0.86 |
| 2013 | -0.23 | 0.98 | 0.03 | -1.52 | -2.71 | 1.10 | 0.26 |
| 2014 | 0.13 | 0.07 | -0.80 | 0.54 | -0.91 | 0.29 | -0.46 |
| 2015 | 0.26 | 2.82 | 2.05 | 2.46 | 1.16 | 2.20 | 1.57 |
| 2016 | 0.16 | 2.81 | 2.12 | 0.57 | -0.48 | 2.86 | 2.23 |
| 2017 | 0.11 | -0.77 | -1.67 | -0.39 | -1.48 | -1.52 | -2.30 |
| 2018 | -0.10 | 0.04 | -0.68 | -1.72 | -2.91 | 0.59 | -0.06 |
| 2019 | -0.08 | -0.23 | -1.05 | -1.41 | -2.48 | -0.06 | -0.78 |
| 2020 | -0.15 | -0.19 | -0.71 | -0.78 | -1.60 | -0.19 | -0.65 |
| 2021 | -0.02 | -0.16 | -0.66 | -0.25 | -1.27 | 0.22 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.69

- Top 1% of name-days: 59% of the gross P&L (26% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.35% against 1.51%).
- Against the market: long side 0.88% a year (Sharpe 0.43), short side 0.65% (Sharpe 0.33; positive = its names lagged the market); long share 57%. Raw: long 8.72%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.30% | 0.22 | 0.30 |
| mid | 90% | 1.36% | 0.95 | 0.35 |
| high | -10% | -0.15% | -0.12 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.124% | -8.2% | 252 |
| AVII@2004-01-02 | SRPT | 0.122% | 8.1% | 2070 |
| TDSC@2004-01-02 | DDD | -0.094% | -6.3% | 2420 |
| FATE@2013-10-01 | FATE | 0.094% | 6.2% | 397 |
| CONN@2004-01-02 | CONN | -0.087% | -5.8% | 1931 |
| EXPR@2010-05-13 | EXPR | 0.079% | 5.3% | 1683 |
| UBNT@2011-10-14 | UI | 0.077% | 5.1% | 2058 |
| CRSP@2016-10-19 | CRSP | 0.075% | 5.0% | 771 |
| HZNP@2011-07-28 | HZNP | 0.073% | 4.8% | 1988 |
| ISIS@2004-01-02 | IONS | -0.072% | -4.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.01074 | 52.8% | 0.5668% | 3.8% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.01026 | -54.9% | 0.5626% | 3.7% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.01021 | 44.0% | 0.4490% | 3.0% |  |
| 2020-03-13 | PTIE@2004-01-02 | SAVA | -0.01576 | 26.7% | -0.4205% | -2.8% |  |
| 2020-10-28 | TUP@2004-01-02 | TUP | 0.01143 | 35.1% | 0.4009% | 2.7% |  |
| 2020-10-16 | CIT@2009-12-10 | CIT | -0.01499 | 26.6% | -0.3995% | -2.7% |  |
| 2018-06-29 | XLRN@2013-09-19 | XLRN | -0.00911 | 42.8% | -0.3900% | -2.6% |  |
| 2018-03-22 | OMER@2009-10-08 | OMER | -0.01090 | 35.3% | -0.3849% | -2.6% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00577 | 65.4% | -0.3775% | -2.5% |  |
| 2016-01-12 | HTWR@2009-02-25 | HTWR | -0.01054 | -35.1% | 0.3701% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 126% of the gross P&L (22% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -1.06% against -1.29%).
- Against the market: long side 0.77% a year (Sharpe 0.14), short side -2.04% (Sharpe -0.38; positive = its names lagged the market); long share -61%. Raw: long 8.30%, short -9.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | -1.19% | -0.27 | 0.28 |
| mid | -2% | 0.03% | 0.01 | 0.34 |
| high | 10% | -0.13% | -0.03 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WVE@2015-11-11 | WVE | 0.468% | -36.3% | 42 |
| DERM@2014-10-03 | DERM | -0.441% | 34.2% | 56 |
| ACHN@2006-10-26 | ACHN | -0.433% | 33.6% | 55 |
| TLRY@2018-07-19 | TLRY | -0.400% | 31.0% | 53 |
| STGS@2004-01-02 | SSI | -0.338% | 26.2% | 97 |
| ITMN@2004-01-02 | ITMN | 0.335% | -26.0% | 123 |
| ICPT@2012-10-11 | ICPT | 0.318% | -24.7% | 144 |
| AVII@2004-01-02 | SRPT | 0.293% | -22.7% | 234 |
| JBL@2004-01-02 | JBL | -0.292% | 22.6% | 285 |
| TDSC@2004-01-02 | DDD | -0.275% | 21.3% | 417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.04544 | 84.4% | -3.8334% | 29.7% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.07186 | 52.8% | 3.7939% | -29.4% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.05811 | -58.3% | -3.3874% | 26.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.02325 | 124.5% | 2.8942% | -22.5% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | -0.05277 | 40.7% | -2.1453% | 16.6% |  |
| 2020-03-24 | ARES@2014-05-02 | ARES | -0.11220 | 18.4% | -2.0652% | 16.0% |  |
| 2020-10-07 | PLUG@2004-01-02 | PLUG | -0.16559 | 12.3% | -2.0355% | 15.8% |  |
| 2020-03-17 | BPA@2004-01-02 | ANIP | -0.05806 | 34.9% | -2.0258% | 15.7% |  |
| 2020-04-06 | MTSI@2012-03-15 | MTSI | -0.11217 | 16.7% | -1.8745% | 14.5% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.02603 | -69.2% | -1.8003% | 14.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.03 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **7,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
