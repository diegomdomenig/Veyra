# r2_ps11_voltime_rev__m7

PS11 main with m = 7 ADV-days.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 15.6% |
| cost-model cost a year | 4.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.03% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.68 |
| residual Sharpe after momentum and reversal | 0.56 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.69 |
| rank IC x 100 | 0.03 | 0.08 |
| IC t-stat | 0.22 | 0.43 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.81 |
| Sharpe, gross, best-net half-life | 0.69 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.56** | -0.01 | 0.86 | 0.90 |
| unsmoothed (h0) | 0.89 | 0.56 | -0.01 | 0.86 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.07 | -0.14 | 0.06 | 0.25 | -0.29 | -0.58 | -0.09 | -0.27 | 0.15 | 0.26 | 0.17 | 0.07 | -0.04 | 0.55 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.89 | -3.39% | 6.15% | 48.8% |
| 2 | -0.34 | 0.76 | -1.16% | 3.51% | 27.9% |
| 5 | -0.07 | 0.72 | -0.26% | 2.57% | 20.4% |
| 10 | 0.08 | 0.69 | 0.30% | 1.96% | 15.6% |
| 20 | 0.05 | 0.51 | 0.19% | 1.48% | 11.7% |
| 40 | -0.08 | 0.25 | -0.34% | 1.12% | 8.9% |
| 60 | -0.17 | 0.11 | -0.73% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.00 | -0.05 | -0.13 | -0.08 | -0.03 | -0.04 | -0.02 | -0.03 | 0.03 | 0.06 | 0.00 | -0.08 | -0.13 | -0.09 | -0.02 | -0.06 | -0.04 | -0.07 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 2.13 | -1.89 | 2.13 | -1.89 | 1.53 | 0.50 |
| 2013 | 0.15 | 1.93 | -2.85 | 1.93 | -2.85 | -0.01 | -1.26 |
| 2014 | -0.36 | -0.61 | -3.50 | -0.61 | -3.50 | -0.70 | -1.50 |
| 2015 | -0.19 | 0.47 | -2.10 | 0.47 | -2.10 | -0.53 | -1.23 |
| 2016 | -0.26 | -0.16 | -3.00 | -0.16 | -3.00 | 1.58 | 0.73 |
| 2017 | 0.38 | 0.99 | -2.49 | 0.99 | -2.49 | 1.18 | 0.11 |
| 2018 | 0.29 | 1.67 | -1.55 | 1.67 | -1.55 | 0.16 | -0.77 |
| 2019 | -0.30 | 0.23 | -2.58 | 0.23 | -2.58 | 2.10 | 1.25 |
| 2020 | 0.57 | 2.10 | 1.28 | 2.10 | 1.28 | 0.96 | 0.68 |
| 2021 | -0.06 | 0.49 | -1.08 | 0.49 | -1.08 | 1.31 | 0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.97% against 3.01%).
- Against the market: long side 1.65% a year (Sharpe 0.89), short side 1.35% (Sharpe 0.83; positive = its names lagged the market); long share 55%. Raw: long 9.51%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.60% | 0.47 | 0.33 |
| mid | 43% | 1.30% | 0.96 | 0.34 |
| high | 37% | 1.10% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BWS@2004-01-02 | CAL | 0.031% | 1.0% | 2517 |
| INSM@2004-01-02 | INSM | 0.029% | 1.0% | 2054 |
| GME@2004-01-02 | GME | -0.028% | -0.9% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.026% | 0.9% | 1742 |
| CVI@2007-10-23 | CVI | -0.026% | -0.8% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.026% | -0.8% | 2517 |
| LYV@2005-12-22 | LYV | 0.025% | 0.8% | 2517 |
| CLF@2004-01-02 | CLF | -0.025% | -0.8% | 2223 |
| CHRS@2014-11-06 | CHRS | 0.025% | 0.8% | 1491 |
| AAVL@2014-07-31 | ADVM | 0.024% | 0.8% | 650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00065 | 281.1% | -0.1815% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1694% | 0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1415% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00057 | 199.7% | -0.1147% | -0.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00106 | 106.0% | -0.1125% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00094 | 108.0% | -0.1019% | -0.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00044 | 230.9% | 0.1019% | 0.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00081 | 121.7% | 0.0989% | 0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00082 | 119.6% | 0.0985% | 0.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00033 | 295.4% | 0.0965% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.05 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **4,384**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
