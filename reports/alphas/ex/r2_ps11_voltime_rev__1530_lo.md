# r2_ps11_voltime_rev__1530_lo

__1530 only after light volume (av_5 < -0.5: the volume clock is longer), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.64 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.85 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 47% / -2% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.24 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -2.08 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 15.3% |
| cost-model cost a year | 11.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.32% / 0.89% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.81 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.64 | 0.47 |
| residual Sharpe after momentum and reversal | 0.64 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.70 |
| rank IC x 100 | 0.06 | 0.00 |
| IC t-stat | 1.24 | 0.01 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.55 |
| Sharpe, gross, best-net half-life | 0.76 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.30 |
| best-net half-life | 10 | 5 |
| style R² | 0.15 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.89 | **0.64** | -0.03 | 0.56 | 0.17 |
| unsmoothed (h0) | 0.64 | 0.35 | 0.08 | 0.83 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.21 | 0.16 | -0.09 | 0.04 | 0.14 | -0.04 | -0.34 | -0.01 | -0.12 | 0.07 | 0.08 | -0.03 | 0.03 | -0.01 | 0.15 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.64 | -9.57% | 14.59% | 115.8% |
| 2 | -0.10 | 0.85 | -0.65% | 5.71% | 45.3% |
| 5 | 0.23 | 0.89 | 1.19% | 3.12% | 24.8% |
| 10 | 0.24 | 0.76 | 1.03% | 1.92% | 15.3% |
| 20 | 0.08 | 0.49 | 0.30% | 1.23% | 9.8% |
| 40 | -0.09 | 0.26 | -0.30% | 0.89% | 7.0% |
| 60 | -0.20 | 0.12 | -0.65% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.05 | -0.09 | -0.10 | -0.04 | -0.04 | -0.03 | -0.02 | -0.06 | -0.10 | -0.03 | -0.05 | -0.03 | -0.06 | -0.08 | 0.00 | 0.04 | 0.03 | 0.04 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 1.01 | 0.23 | 0.25 | -1.83 | 0.89 | 0.26 |
| 2013 | -0.06 | -0.78 | -2.04 | 0.62 | -3.19 | -1.72 | -2.67 |
| 2014 | -0.00 | 1.73 | 0.88 | -0.85 | -3.07 | 1.96 | 1.30 |
| 2015 | 0.08 | -0.07 | -0.81 | 0.99 | -0.94 | -0.60 | -1.16 |
| 2016 | 0.06 | 0.69 | 0.05 | 1.04 | -0.81 | 0.51 | -0.02 |
| 2017 | 0.32 | 1.11 | 0.23 | 1.51 | -1.03 | 1.18 | 0.49 |
| 2018 | 0.04 | 0.61 | -0.11 | -0.42 | -2.62 | 0.94 | 0.41 |
| 2019 | -0.19 | 1.48 | 0.78 | 1.15 | -0.28 | 1.50 | 0.95 |
| 2020 | 0.19 | 1.49 | 1.07 | 0.60 | -0.50 | 1.45 | 1.11 |
| 2021 | 0.24 | 1.02 | 0.51 | 1.34 | -0.31 | 0.65 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.89

- Top 1% of name-days: 126% of the gross P&L (47% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 3.92% against 4.56%).
- Against the market: long side 3.35% a year (Sharpe 0.63), short side 1.21% (Sharpe 0.28; positive = its names lagged the market); long share 74%. Raw: long 11.22%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.59% | 0.17 | 0.43 |
| mid | 56% | 2.54% | 0.90 | 0.36 |
| high | 31% | 1.42% | 0.60 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DFNS@2020-03-23 | IRNT | -0.309% | -6.8% | 36 |
| HGSI@2004-01-02 |  | 0.281% | 6.2% | 170 |
| NABI@2004-01-02 | VXRT | -0.249% | -5.5% | 290 |
| ESPR@2013-06-26 | ESPR | -0.211% | -4.6% | 1590 |
| OCN@2004-01-02 | OCN | 0.209% | 4.6% | 838 |
| BCEI@2011-12-15 |  | 0.202% | 4.4% | 1503 |
| LAKE@2004-01-02 | LAKE | -0.189% | -4.2% | 453 |
| LJPC@2004-01-02 | LJPC | 0.180% | 3.9% | 652 |
| AVII@2004-01-02 | SRPT | -0.176% | -3.9% | 2272 |
| APT@2004-01-02 | APT | 0.169% | 3.7% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02911 | 97.6% | 2.8419% | 6.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.03323 | 78.6% | -2.6138% | -5.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.02047 | 92.5% | 1.8932% | 4.2% |  |
| 2021-12-16 | DFNS@2020-03-23 | IRNT | 0.04898 | -31.5% | -1.5415% | -3.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01214 | 109.7% | 1.3315% | 2.9% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.01554 | 82.0% | 1.2738% | 2.8% |  |
| 2020-06-10 | LAKE@2004-01-02 | LAKE | -0.06072 | 20.4% | -1.2394% | -2.7% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.01742 | 68.7% | 1.1962% | 2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00776 | 146.0% | 1.1328% | 2.5% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.01547 | 72.9% | 1.1271% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 33% of the gross P&L (13% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 4.07% against 5.27%).
- Against the market: long side 5.38% a year (Sharpe 0.65), short side -0.11% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 13.01%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 1.20% | 0.21 | 0.41 |
| mid | 55% | 2.89% | 0.56 | 0.36 |
| high | 22% | 1.18% | 0.31 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXFT@2013-06-26 | LXFT | 0.748% | 14.2% | 72 |
| PTCT@2013-06-20 | PTCT | 0.479% | 9.1% | 105 |
| HGSI@2004-01-02 | HGSI | 0.397% | 7.5% | 16 |
| DFNS@2020-03-23 | IRNT | -0.396% | -7.5% | 35 |
| ENDP@2004-01-02 | ENDP | 0.369% | 7.0% | 96 |
| ASPS@2009-08-10 | ASPS | -0.332% | -6.3% | 239 |
| XNPT@2005-06-02 | XNPT | 0.321% | 6.1% | 43 |
| PVTL@2018-04-20 |  | 0.319% | 6.1% | 43 |
| CLVS@2011-11-16 | CLVS | 0.286% | 5.4% | 220 |
| SGMO@2004-01-02 | SGMO | 0.267% | 5.1% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.09294 | 82.0% | 7.6170% | 14.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.04324 | 97.6% | 4.2215% | 8.0% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | 0.07769 | 43.2% | 3.3546% | 6.4% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.04482 | 68.7% | 3.0778% | 5.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.02024 | 146.0% | 2.9556% | 5.6% |  |
| 2020-05-18 | AER@2006-11-21 | AER | 0.14000 | 15.6% | 2.1820% | 4.1% |  |
| 2020-05-18 | TCBI@2004-01-02 | TCBI | -0.13610 | 15.8% | -2.1498% | -4.1% |  |
| 2015-01-13 | ECOM@2013-05-23 | ECOM | -0.03885 | -53.5% | 2.0795% | 4.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.02122 | 92.8% | 1.9687% | 3.7% |  |
| 2018-03-07 | RGNX@2015-09-17 | RGNX | -0.07086 | 26.9% | -1.9064% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.11 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **7,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
