# r2_ma21_release_morning_gap__dur_split_mkt

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: ``__dur_split`` with the un-demeaned exposure B(DUR), market (and style) neutral.

Family MA, catalogue idea MA21; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -22% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0103 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 3.19 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0113 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.48 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 19% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.71.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.62 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.61 | 0.47 |
| residual Sharpe after momentum and reversal | 0.62 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.62 |
| rank IC x 100 | 1.03 | 1.10 |
| IC t-stat | 3.19 | 2.63 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.57 |
| Sharpe, gross, best-net half-life | 0.29 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.13 |
| best-net half-life | 20 | 60 |
| style R² | 0.12 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.61 | **0.62** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.61 | 0.62 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | -0.13 | -0.08 | 0.06 | -0.10 | -0.19 | 0.08 | -0.20 | -0.06 | 0.18 | 0.14 | 0.10 | 0.10 | -0.18 | 0.12 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.48 | 0.61 | -3.40% | 4.15% | 33.0% |
| 2 | -0.94 | 0.46 | -2.16% | 3.05% | 24.2% |
| 5 | -0.67 | 0.32 | -1.77% | 2.38% | 18.9% |
| 10 | -0.32 | 0.19 | -0.92% | 1.21% | 9.6% |
| 20 | -0.10 | 0.29 | -0.28% | 0.83% | 6.6% |
| 40 | -0.14 | 0.19 | -0.38% | 0.66% | 5.2% |
| 60 | -0.15 | 0.15 | -0.41% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.03 | 0.44 | 0.42 | 0.03 | -0.25 | 0.12 | 0.03 | 0.31 | 0.14 | -0.16 | 0.11 | -0.06 | 0.43 | -0.21 | 0.49 | -0.44 | 0.14 | 0.02 | 0.21 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.18 | -4.48 | -0.18 | -4.48 | 1.70 | 1.29 |
| 2013 | 0.72 | 0.33 | -4.70 | 0.33 | -4.70 | 0.71 | 0.06 |
| 2014 | 0.83 | 0.87 | -3.06 | 0.87 | -3.06 | 1.37 | 0.63 |
| 2015 | 1.39 | 0.68 | -3.25 | 0.68 | -3.25 | 1.45 | 1.13 |
| 2016 | 1.38 | -0.12 | -2.84 | -0.12 | -2.84 | 1.88 | 1.58 |
| 2017 | 0.70 | 0.52 | -3.48 | 0.52 | -3.48 | -1.48 | -1.91 |
| 2018 | 1.33 | 0.95 | -2.24 | 0.95 | -2.24 | -0.81 | -1.61 |
| 2019 | 2.06 | 1.26 | -1.07 | 1.26 | -1.07 | -0.12 | -0.48 |
| 2020 | 0.83 | 0.55 | -1.53 | 0.55 | -1.53 | -0.92 | -1.13 |
| 2021 | 1.14 | 0.91 | -2.77 | 0.91 | -2.77 | 0.54 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.61

- Top 1% of name-days: -22% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.79% against 0.80%).
- Against the market: long side 0.32% a year (Sharpe 0.42), short side 0.49% (Sharpe 0.66; positive = its names lagged the market); long share 39%. Raw: long 1.32%, short -0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.22% | 0.52 | 0.06 |
| mid | 48% | 0.38% | 0.74 | 0.06 |
| high | 25% | 0.20% | 0.30 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.036% | -4.5% | 190 |
| STRP@2013-08-01 | STRP | -0.022% | -2.8% | 43 |
| SSP@2004-01-02 | SSP | 0.021% | 2.6% | 394 |
| CRZO@2004-01-02 | CRZO | -0.019% | -2.3% | 378 |
| SEMG@2010-11-11 | SEMG | -0.017% | -2.1% | 320 |
| KRA@2009-12-17 | KRA | 0.017% | 2.1% | 470 |
| INCY@2004-01-02 | INCY | 0.015% | 1.9% | 479 |
| WLL@2004-01-02 | WLL | -0.015% | -1.8% | 393 |
| OMER@2009-10-08 | OMER | -0.014% | -1.7% | 272 |
| STRA@2004-01-02 | STRA | 0.013% | 1.7% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00099 | 151.2% | -0.1504% | -1.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00210 | -61.3% | 0.1285% | 1.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00146 | -84.5% | -0.1233% | -1.5% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00094 | 112.4% | -0.1057% | -1.3% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00150 | -64.1% | 0.0963% | 1.2% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00166 | -54.7% | 0.0909% | 1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00090 | 99.8% | 0.0899% | 1.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00132 | 60.8% | 0.0804% | 1.0% |  |
| 2020-03-13 | SM@2004-01-02 | SM | -0.00206 | 35.5% | -0.0732% | -0.9% |  |
| 2020-08-10 | OMER@2009-10-08 | OMER | -0.00133 | 50.9% | -0.0679% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 1.10 | 1.14 |

## Trials

Trials in this window, every evaluation counted: **42,926**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
