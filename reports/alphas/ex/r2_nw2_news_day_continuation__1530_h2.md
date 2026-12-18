# r2_nw2_news_day_continuation__1530_h2

[1530] as __1530 held two sessions: z1530[t] at row t, z[t]/2 at t+1.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 24% / 30% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.40 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0038 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.66% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.31.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.58 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.58 |
| residual Sharpe after momentum and reversal | 0.40 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.76 |
| rank IC x 100 | -0.07 | -0.01 |
| IC t-stat | -1.40 | -0.13 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.92 |
| Sharpe, gross, best-net half-life | 0.40 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.27 |
| best-net half-life | 60 | 2 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.40** | 0.15 | -0.08 | 0.08 |
| unsmoothed (h0) | 0.31 | 0.42 | 0.01 | -0.46 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.15 | -0.04 | 0.08 | -0.06 | -0.01 | 0.24 | 0.12 | 0.08 | 0.12 | -0.05 | -0.07 | -0.01 | -0.04 | 0.07 | 0.10 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 0.31 | -11.32% | 14.92% | 118.4% |
| 2 | -0.59 | 0.28 | -4.01% | 5.65% | 44.8% |
| 5 | -0.33 | 0.32 | -1.58% | 2.83% | 22.5% |
| 10 | -0.36 | 0.20 | -1.21% | 1.62% | 12.8% |
| 20 | -0.24 | 0.22 | -0.67% | 1.02% | 8.1% |
| 40 | -0.04 | 0.33 | -0.12% | 0.73% | 5.8% |
| 60 | 0.05 | 0.40 | 0.14% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.01 | -0.02 | 0.03 | -0.04 | -0.02 | 0.02 | 0.02 | -0.01 | -0.03 | 0.05 | -0.05 | 0.08 | 0.06 | -0.03 | 0.09 | 0.03 | 0.03 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.07 | -0.39 | -1.18 | -2.63 | 0.07 | -0.39 |
| 2013 | 0.01 | 0.84 | 0.33 | 2.25 | 0.52 | 0.84 | 0.33 |
| 2014 | -0.32 | -0.04 | -0.29 | -1.08 | -2.84 | -0.04 | -0.29 |
| 2015 | 0.02 | -0.14 | -0.49 | -0.10 | -1.16 | -0.14 | -0.49 |
| 2016 | -0.23 | -0.95 | -1.40 | -0.53 | -1.88 | -0.95 | -1.40 |
| 2017 | 0.22 | 1.77 | 1.39 | 1.67 | 0.15 | 1.77 | 1.39 |
| 2018 | -0.01 | 1.46 | 1.10 | -0.18 | -1.60 | 1.46 | 1.10 |
| 2019 | -0.13 | 0.32 | 0.00 | 0.85 | -0.13 | 0.32 | 0.00 |
| 2020 | 0.21 | 0.49 | 0.19 | 1.14 | 0.54 | 0.49 | 0.19 |
| 2021 | -0.23 | 0.46 | 0.13 | 0.68 | -0.61 | 0.46 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 23% of the gross P&L (24% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.87% against 1.04%).
- Against the market: long side 0.39% a year (Sharpe 0.15), short side 0.66% (Sharpe 0.27; positive = its names lagged the market); long share 37%. Raw: long 8.24%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.71% | 0.47 | 0.26 |
| mid | 86% | 0.89% | 0.50 | 0.34 |
| high | -54% | -0.56% | -0.41 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | 0.419% | 40.2% | 883 |
| ICPT@2012-10-11 | ICPT | 0.147% | 14.1% | 2009 |
| PBYI@2012-10-19 | PBYI | -0.145% | -13.9% | 1848 |
| DCPH@2017-09-28 | DCPH | -0.144% | -13.8% | 755 |
| VRX@2004-01-02 | BHC | 0.139% | 13.3% | 2517 |
| HRTX@2014-01-23 | HRTX | -0.108% | -10.3% | 1583 |
| ITCI@2014-01-31 | ITCI | -0.107% | -10.3% | 1594 |
| PRTA@2012-12-21 | PRTA | 0.105% | 10.0% | 1894 |
| IDIX@2004-07-22 | IDIX | 0.102% | 9.8% | 204 |
| TBRG@2018-07-17 | RPAY | -0.100% | -9.6% | 437 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.04870 | 61.6% | 3.0004% | 28.8% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.05211 | -30.0% | -1.5624% | -15.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00376 | 295.4% | -1.1112% | -10.7% |  |
| 2014-01-13 | ICPT@2012-10-11 | ICPT | 0.05959 | -18.3% | -1.0889% | -10.5% |  |
| 2020-08-07 | DVAX@2004-02-19 | DVAX | -0.08666 | -11.8% | 1.0218% | 9.8% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.04389 | -22.6% | 0.9899% | 9.5% |  |
| 2019-01-07 | DCPH@2017-09-28 | DCPH | -0.07108 | 13.4% | -0.9535% | -9.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.01044 | 86.9% | -0.9069% | -8.7% |  |
| 2012-01-10 | IDIX@2004-07-22 | IDIX | 0.03564 | 24.2% | 0.8634% | 8.3% |  |
| 2020-08-11 | DVAX@2004-02-19 | DVAX | -0.08644 | -9.1% | 0.7879% | 7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: 127% of the gross P&L (17% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 4.71% against 3.79%).
- Against the market: long side 0.41% a year (Sharpe 0.05), short side 3.36% (Sharpe 0.35; positive = its names lagged the market); long share 11%. Raw: long 7.44%, short -3.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 154% | 5.85% | 0.86 | 0.18 |
| mid | 6% | 0.21% | 0.02 | 0.24 |
| high | -60% | -2.27% | -0.41 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 | IMMU | -1.247% | -32.9% | 27 |
| OMER@2009-10-08 | OMER | 1.044% | 27.5% | 78 |
| AVII@2004-01-02 | SRPT | -0.592% | -15.6% | 152 |
| CYTK@2004-04-29 | CYTK | 0.475% | 12.5% | 48 |
| RLYP@2013-11-15 | RLYP | -0.458% | -12.1% | 16 |
| ICPT@2012-10-11 | ICPT | 0.442% | 11.6% | 74 |
| EGRX@2014-02-12 | EGRX | -0.424% | -11.2% | 59 |
| BLCM@2014-12-18 | BLCM | 0.420% | 11.1% | 26 |
| MRNA@2018-12-07 | MRNA | 0.417% | 11.0% | 109 |
| ACOR@2006-02-10 | ACOR | 0.393% | 10.4% | 78 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.13635 | 99.8% | -13.6060% | -35.9% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.14759 | 72.0% | 10.6303% | 28.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.07817 | 77.5% | -6.0607% | -16.0% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | -0.16926 | 35.7% | -6.0363% | -15.9% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.07130 | -62.8% | 4.4795% | 11.8% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.06893 | 61.6% | 4.2466% | 11.2% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.25047 | 14.8% | -3.7117% | -9.8% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.05861 | 57.0% | -3.3393% | -8.8% |  |
| 2020-03-13 | EBS@2006-11-15 | EBS | 0.13381 | 22.2% | 2.9673% | 7.8% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.13206 | 21.2% | -2.8014% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.01 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **24,712**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
