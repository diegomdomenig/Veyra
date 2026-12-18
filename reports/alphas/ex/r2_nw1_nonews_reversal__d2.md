# r2_nw1_nonews_reversal__d2

Minus z[t-2] + z[t-1], both sessions NONEWS, no non-LIST article known on t.

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.86 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.09 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 14% / -2% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.19 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 18.6% |
| cost-model cost a year | 6.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 1.05% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.88 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.88 | 0.64 |
| residual Sharpe after momentum and reversal | 0.86 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.90 |
| rank IC x 100 | 0.01 | 0.14 |
| IC t-stat | 0.09 | 0.90 |
| P&L t-stat, gross, unsmoothed | 2.36 | 1.98 |
| Sharpe, gross, best-net half-life | 0.81 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.07 | **0.86** | -0.01 | 0.78 | 0.81 |
| unsmoothed (h0) | 0.88 | 0.46 | -0.00 | 0.64 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.04 | -0.09 | 0.05 | 0.24 | -0.35 | -0.58 | -0.11 | -0.28 | 0.19 | 0.29 | 0.20 | 0.20 | -0.05 | 0.58 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.36 | 0.88 | -11.21% | 13.89% | 110.3% |
| 2 | -1.19 | 1.07 | -3.85% | 7.09% | 56.2% |
| 5 | -0.49 | 1.03 | -1.56% | 4.56% | 36.2% |
| 10 | -0.13 | 0.98 | -0.41% | 3.25% | 25.8% |
| 20 | 0.00 | 0.81 | 0.01% | 2.35% | 18.6% |
| 40 | -0.04 | 0.55 | -0.12% | 1.75% | 13.9% |
| 60 | -0.10 | 0.40 | -0.34% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.14 | 0.05 | -0.22 | -0.02 | 0.05 | 0.04 | -0.09 | -0.19 | -0.00 | 0.14 | 0.18 | 0.04 | -0.14 | -0.02 | 0.04 | 0.06 | 0.01 | -0.07 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 2.77 | -1.37 | 3.59 | -4.50 | 2.32 | 1.13 |
| 2013 | 0.01 | 2.93 | -2.17 | 2.15 | -6.58 | 0.98 | -0.46 |
| 2014 | -0.18 | 0.20 | -2.68 | -0.67 | -6.47 | -0.14 | -0.99 |
| 2015 | 0.27 | 0.97 | -1.81 | 0.88 | -4.49 | -0.55 | -1.29 |
| 2016 | -0.42 | -0.49 | -3.39 | -0.07 | -5.39 | 0.94 | -0.10 |
| 2017 | 0.06 | 1.22 | -2.22 | 0.90 | -5.96 | 1.48 | 0.36 |
| 2018 | 0.06 | 1.09 | -2.46 | 1.12 | -5.44 | 0.10 | -0.95 |
| 2019 | -0.62 | -0.17 | -3.28 | -1.15 | -7.14 | 1.60 | 0.52 |
| 2020 | 0.77 | 2.34 | 1.26 | 2.41 | 0.43 | 1.18 | 0.75 |
| 2021 | -0.32 | 0.76 | -1.00 | -0.01 | -3.55 | 1.17 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.07

- Top 1% of name-days: 66% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.49% against 3.48%).
- Against the market: long side 1.84% a year (Sharpe 1.07), short side 1.64% (Sharpe 0.91; positive = its names lagged the market); long share 53%. Raw: long 9.72%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.64% | 0.45 | 0.38 |
| mid | 46% | 1.59% | 1.08 | 0.35 |
| high | 36% | 1.26% | 1.17 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.042% | 1.2% | 1951 |
| CVI@2007-10-23 | CVI | -0.037% | -1.1% | 2517 |
| CWEI@2004-01-02 |  | -0.037% | -1.1% | 1340 |
| ARVN@2018-09-27 | ARVN | -0.036% | -1.0% | 521 |
| INSM@2004-01-02 | INSM | 0.035% | 1.0% | 2055 |
| SPPI@2004-01-02 | SPPI | 0.033% | 0.9% | 1590 |
| ACHC@2011-11-01 | ACHC | 0.032% | 0.9% | 2263 |
| PATK@2004-01-02 | PATK | -0.032% | -0.9% | 1491 |
| FIZ@2004-01-02 | FIZZ | -0.031% | -0.9% | 1471 |
| XONE@2013-02-07 |  | -0.031% | -0.9% | 1195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2943% | 0.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00291 | 95.1% | -0.2764% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00153 | 145.0% | 0.2217% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00152 | 119.6% | 0.1823% | 0.5% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00326 | 53.2% | -0.1736% | -0.5% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.00333 | 51.8% | 0.1725% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00059 | 281.1% | -0.1654% | -0.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00193 | 84.4% | 0.1625% | 0.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00247 | 65.5% | -0.1618% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00144 | 108.0% | -0.1560% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 63% of the gross P&L (14% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.95% against 2.94%).
- Against the market: long side 1.57% a year (Sharpe 0.88), short side 1.36% (Sharpe 0.68; positive = its names lagged the market); long share 54%. Raw: long 9.46%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.01% | 0.68 | 0.39 |
| mid | 34% | 1.01% | 0.59 | 0.35 |
| high | 31% | 0.91% | 0.83 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.063% | 2.1% | 1296 |
| FLR@2004-01-02 | FLR | 0.042% | 1.4% | 1614 |
| CHRS@2014-11-06 | CHRS | 0.041% | 1.4% | 1075 |
| TK@2004-01-02 | TK | -0.037% | -1.2% | 1474 |
| ICPT@2012-10-11 | ICPT | -0.037% | -1.2% | 1221 |
| CWEI@2004-01-02 |  | -0.036% | -1.2% | 1130 |
| WNC@2004-01-02 | WNC | 0.035% | 1.2% | 2097 |
| LCI@2004-01-02 | LCI | 0.035% | 1.2% | 1147 |
| HIIQ@2013-02-08 |  | 0.034% | 1.1% | 525 |
| ARVN@2018-09-27 | ARVN | -0.033% | -1.1% | 381 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00477 | 76.2% | 0.3631% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00115 | 295.4% | 0.3412% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00306 | 95.1% | -0.2908% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00184 | 145.0% | 0.2662% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00131 | 193.5% | 0.2543% | 0.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00403 | 62.9% | -0.2538% | -0.9% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.00695 | -35.2% | 0.2446% | 0.8% |  |
| 2020-03-18 | ATKR@2016-06-10 | ATKR | 0.00568 | -40.8% | -0.2316% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2280% | -0.8% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.00412 | 51.8% | 0.2131% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.03 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **16,256**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
