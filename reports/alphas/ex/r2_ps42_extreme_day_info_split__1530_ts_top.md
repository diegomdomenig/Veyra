# r2_ps42_extreme_day_info_split__1530_ts_top

__1530_ts within the more liquid half (63-session dollar volume).

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.80 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.88 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 23% / 57% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 0.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.71 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.99% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.89 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.24 | 0.38 |
| residual Sharpe after momentum and reversal | 0.80 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.82 |
| rank IC x 100 | 0.10 | 0.09 |
| IC t-stat | 1.03 | 0.81 |
| P&L t-stat, gross, unsmoothed | 0.71 | 1.10 |
| Sharpe, gross, best-net half-life | 0.86 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.51 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.89 | **0.80** | 0.08 | 0.08 | 0.02 |
| unsmoothed (h0) | 0.24 | 0.19 | -0.00 | 0.11 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.06 | 0.07 | -0.06 | -0.02 | 0.12 | 0.18 | -0.10 | 0.06 | 0.06 | -0.09 | -0.02 | 0.04 | -0.01 | 0.07 | 0.09 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.24 | -6.37% | 7.64% | 60.6% |
| 2 | -0.21 | 0.59 | -0.98% | 3.56% | 28.3% |
| 5 | 0.27 | 0.86 | 1.18% | 2.39% | 18.9% |
| 10 | 0.39 | 0.89 | 1.37% | 1.56% | 12.4% |
| 20 | 0.43 | 0.86 | 1.11% | 0.85% | 6.7% |
| 40 | 0.12 | 0.47 | 0.24% | 0.49% | 3.9% |
| 60 | 0.11 | 0.48 | 0.19% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.01 | 0.03 | 0.10 | 0.03 | -0.04 | 0.10 | 0.07 | 0.00 | 0.09 | 0.18 | 0.07 | 0.00 | 0.13 | 0.10 | 0.12 | -0.01 | 0.10 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.84 | -1.52 | -1.19 | -2.67 | -0.64 | -1.14 |
| 2013 | 0.18 | 1.43 | 0.81 | 1.84 | 0.32 | 0.68 | 0.08 |
| 2014 | -0.19 | 1.22 | 0.33 | -0.73 | -2.61 | 1.86 | 1.20 |
| 2015 | 0.28 | 1.52 | 0.71 | 0.88 | -0.77 | 0.51 | -0.02 |
| 2016 | 0.55 | 0.48 | 0.05 | 0.55 | -0.58 | 0.81 | 0.43 |
| 2017 | -0.00 | 0.87 | 0.32 | -0.05 | -1.51 | 1.05 | 0.55 |
| 2018 | -0.32 | 1.66 | 0.88 | -0.93 | -2.60 | 1.24 | 0.60 |
| 2019 | -0.00 | 1.85 | 1.12 | 0.50 | -0.92 | 0.52 | 0.06 |
| 2020 | 1.01 | 0.80 | 0.42 | 2.34 | 1.57 | 1.39 | 1.04 |
| 2021 | -0.29 | 1.19 | 0.88 | -0.86 | -1.81 | 1.48 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.89

- Top 1% of name-days: 92% of the gross P&L (23% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.74% against 3.14%).
- Against the market: long side 2.48% a year (Sharpe 0.75), short side 0.66% (Sharpe 0.22; positive = its names lagged the market); long share 79%. Raw: long 7.70%, short -4.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.01% | -0.16 | 0.00 |
| mid | 17% | 0.52% | 0.27 | 0.28 |
| high | 84% | 2.62% | 0.88 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.794% | 25.3% | 645 |
| ICPT@2012-10-11 | ICPT | 0.241% | 7.7% | 906 |
| NTNX@2016-09-30 | NTNX | -0.187% | -6.0% | 451 |
| CCE@2010-10-04 | CCEP | 0.177% | 5.6% | 1072 |
| STAA@2004-01-02 | STAA | 0.138% | 4.4% | 81 |
| EPAM@2012-02-08 | EPAM | 0.137% | 4.4% | 717 |
| DKS@2004-01-02 | DKS | 0.123% | 3.9% | 528 |
| AMGN@2004-01-02 | AMGN | 0.123% | 3.9% | 1298 |
| SYMC@2004-01-02 | NLOK | 0.121% | 3.9% | 1319 |
| SMG@2004-01-02 | SMG | 0.118% | 3.8% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.02720 | 134.8% | 3.6682% | 11.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.02654 | 92.7% | 2.4607% | 7.8% |  |
| 2016-05-31 | CCE@2010-10-04 | CCE | -0.06227 | -24.7% | 1.5388% | 4.9% |  |
| 2017-02-01 | CTXS@2004-01-02 | CTXS | -0.07031 | -21.9% | 1.5382% | 4.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.01414 | 108.0% | -1.5275% | -4.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.02074 | 67.9% | 1.4079% | 4.5% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.02669 | 51.1% | 1.3635% | 4.3% |  |
| 2021-01-28 | GME@2004-01-02 | GME | 0.02970 | -44.3% | -1.3154% | -4.2% |  |
| 2012-01-12 | DKS@2004-01-02 | DKS | 0.08791 | 12.5% | 1.0964% | 3.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | 0.01336 | -60.0% | -0.8013% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 140% of the gross P&L (15% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 1.65% against 1.37%).
- Against the market: long side -1.26% a year (Sharpe -0.28), short side 2.60% (Sharpe 0.54; positive = its names lagged the market); long share -94%. Raw: long 1.36%, short 0.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | -29% | -0.40% | -0.11 | 0.13 |
| high | 129% | 1.77% | 0.40 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.309% | -22.6% | 70 |
| I@2013-04-18 | I | 0.287% | 20.9% | 4 |
| CLR@2007-05-15 | CLR | -0.247% | -18.0% | 85 |
| LEA@2009-11-20 | LEA | 0.241% | 17.6% | 77 |
| CRZO@2004-01-02 | CRZO | -0.237% | -17.3% | 61 |
| KITE@2014-06-20 | KITE | 0.219% | 16.0% | 8 |
| QEPw@2010-06-16 | QEP | 0.217% | 15.8% | 58 |
| BRCM@2004-01-02 |  | 0.203% | 14.9% | 27 |
| FIRE@2007-03-09 | FIRE | -0.203% | -14.8% | 12 |
| ESPR@2013-06-26 | ESPR | -0.200% | -14.6% | 18 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.03200 | 108.0% | -3.4559% | -25.3% |  |
| 2013-07-24 | BRCM@2004-01-02 | BRCM | -0.15268 | -15.1% | 2.3120% | 16.9% |  |
| 2017-03-01 | KITE@2014-06-20 | KITE | 0.17777 | 12.5% | 2.2231% | 16.3% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.05190 | 37.5% | -1.9483% | -14.2% |  |
| 2021-01-14 | GME@2004-01-02 | GME | 0.07163 | 27.1% | 1.9413% | 14.2% |  |
| 2014-12-17 | WLL@2004-01-02 | WLL | 0.11352 | 16.0% | 1.8135% | 13.3% |  |
| 2018-11-16 | TSRO@2012-06-28 | TSRO | 0.05707 | 31.5% | 1.7965% | 13.1% |  |
| 2016-07-28 | N@2007-12-20 | N | 0.09345 | 18.4% | 1.7187% | 12.6% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | -0.05598 | -30.7% | 1.7172% | 12.6% |  |
| 2021-11-22 | FTCH@2018-09-21 | FTCH | -0.11108 | -14.4% | 1.5986% | 11.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.00 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **38,600**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
