# r2_nw3_bad_news_drift_asymmetry__ctrl_1530_nonews

[1530] no-news contrast for __1530: the same score where no article of any kind is known by 15:30 of t, gated.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.30** |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.26 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 13% / 13% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.26 |
| Sharpe, net, traded one session later | -0.99 |
| Sharpe, net of the cost model ($100M) | -1.62 |
| annual return, net of 5 bps | -1.98% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.60% / -0.33% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.30 | -0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.30 | -0.15 |
| residual Sharpe after momentum and reversal | 0.25 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.12 |
| rank IC x 100 | -0.05 | -0.13 |
| IC t-stat | -0.58 | -1.40 |
| P&L t-stat, gross, unsmoothed | -0.88 | -0.48 |
| Sharpe, gross, best-net half-life | -0.46 | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.01 | -0.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.30 | **0.25** | -0.03 | -0.35 | 0.38 |
| unsmoothed (h0) | -0.30 | 0.25 | -0.03 | -0.35 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.30 | -0.09 | 0.09 | -0.02 | -0.15 | 0.55 | 0.28 | 0.19 | 0.25 | -0.27 | -0.32 | -0.19 | -0.20 | 0.10 | 0.50 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.26 | -0.30 | -6.92% | 6.02% | 47.8% |
| 2 | -2.51 | -0.73 | -5.27% | 3.48% | 27.6% |
| 5 | -2.18 | -0.82 | -4.30% | 2.44% | 19.4% |
| 10 | -1.94 | -0.87 | -3.65% | 1.77% | 14.1% |
| 20 | -1.62 | -0.80 | -3.03% | 1.28% | 10.1% |
| 40 | -1.24 | -0.62 | -2.39% | 0.95% | 7.5% |
| 60 | -1.01 | -0.46 | -1.98% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.01 | -0.07 | -0.03 | 0.06 | 0.12 | 0.12 | 0.12 | 0.09 | 0.10 | 0.03 | -0.04 | -0.03 | 0.03 | 0.04 | 0.00 | -0.02 | -0.03 | -0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.70 | -4.19 | 0.70 | -4.19 | -2.14 | -2.88 |
| 2013 | 0.17 | 0.39 | -4.71 | 0.39 | -4.71 | 1.04 | 0.30 |
| 2014 | 0.16 | 2.06 | -1.67 | 2.06 | -1.67 | 1.17 | 0.54 |
| 2015 | -0.06 | 0.33 | -2.94 | 0.33 | -2.94 | 1.04 | 0.59 |
| 2016 | 0.02 | -0.46 | -3.67 | -0.46 | -3.67 | -1.44 | -2.05 |
| 2017 | -0.30 | -1.54 | -5.82 | -1.54 | -5.82 | -0.66 | -1.39 |
| 2018 | -0.24 | -1.47 | -5.71 | -1.47 | -5.71 | 0.34 | -0.27 |
| 2019 | 0.16 | 0.46 | -2.69 | 0.46 | -2.69 | -1.36 | -1.86 |
| 2020 | -0.41 | -1.48 | -3.02 | -1.48 | -3.02 | -1.39 | -1.75 |
| 2021 | -0.01 | -0.59 | -3.15 | -0.59 | -3.15 | -0.95 | -1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.30

- Top 1% of name-days: 77% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.52% against -0.65%).
- Against the market: long side -0.63% a year (Sharpe -0.70), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 96%. Raw: long 7.25%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | -0.45% | -0.43 | 0.34 |
| mid | 4% | -0.03% | -0.02 | 0.34 |
| high | 26% | -0.17% | -0.20 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 | TSRO | -0.053% | 8.1% | 1016 |
| WATT@2014-03-28 | WATT | -0.037% | 5.8% | 419 |
| SM@2004-01-02 | SM | 0.035% | -5.4% | 1825 |
| FN@2010-06-25 | FN | 0.034% | -5.2% | 1842 |
| CZR@2012-02-08 | CZR | 0.031% | -4.9% | 1130 |
| OKE@2004-01-02 | OKE | 0.031% | -4.8% | 2044 |
| DNOWw@2014-05-20 | DNOW | -0.031% | 4.8% | 1141 |
| ARDX@2014-06-19 | ARDX | -0.031% | 4.8% | 282 |
| DCPH@2017-09-28 | DCPH | -0.030% | 4.7% | 559 |
| AVII@2004-01-02 | SRPT | -0.030% | 4.6% | 1136 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00269 | 108.0% | -0.2910% | 4.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00274 | 92.6% | -0.2539% | 3.9% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00252 | -91.8% | 0.2310% | -3.6% | yes |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00253 | -87.3% | 0.2210% | -3.4% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00181 | 119.6% | -0.2162% | 3.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00242 | 83.4% | -0.2022% | 3.1% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00241 | 79.9% | -0.1930% | 3.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00154 | 110.5% | -0.1703% | 2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00115 | 145.0% | -0.1674% | 2.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00055 | 295.4% | -0.1619% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.01 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **33,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
