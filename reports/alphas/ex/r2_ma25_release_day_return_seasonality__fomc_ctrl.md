# r2_ma25_release_day_return_seasonality__fomc_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the main on FOMC statement eves only).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.34** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.56 / -0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.30 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 11% / -4% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.41 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.75% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.34 | -0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.34 | -0.05 |
| residual Sharpe after momentum and reversal | -0.56 | -0.17 |
| Sharpe, gross, returns clipped at ±30% | -0.30 | -0.02 |
| rank IC x 100 | -0.01 | 0.04 |
| IC t-stat | -0.17 | 0.46 |
| P&L t-stat, gross, unsmoothed | -1.09 | -0.17 |
| Sharpe, gross, best-net half-life | -0.37 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.36 |
| best-net half-life | 60 | 5 |
| style R² | 0.16 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.34 | **-0.56** | 0.06 | 0.04 | 0.08 |
| unsmoothed (h0) | -0.34 | -0.56 | 0.06 | 0.04 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | 0.19 | 0.08 | -0.11 | 0.15 | 0.21 | -0.22 | 0.15 | 0.05 | -0.14 | -0.08 | -0.11 | -0.07 | 0.17 | 0.16 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.41 | -0.34 | -5.17% | 4.60% | 36.5% |
| 2 | -0.82 | -0.39 | -1.03% | 0.30% | 2.4% |
| 5 | -0.79 | -0.37 | -0.98% | 0.27% | 2.2% |
| 10 | -0.79 | -0.38 | -0.98% | 0.26% | 2.0% |
| 20 | -0.80 | -0.40 | -0.99% | 0.24% | 1.9% |
| 40 | -0.79 | -0.40 | -0.97% | 0.23% | 1.9% |
| 60 | -0.77 | -0.37 | -0.93% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.05 | 0.01 | 0.00 | 0.01 | 0.03 | -0.02 | -0.03 | -0.02 | -0.00 | -0.00 | -0.02 | -0.02 | -0.03 | -0.02 | 0.00 | 0.04 | 0.01 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.03 | -4.58 | 0.03 | -4.58 | 0.30 | -0.18 |
| 2013 | 0.14 | 0.80 | -4.49 | 0.80 | -4.49 | -0.92 | -1.43 |
| 2014 | -0.19 | -1.35 | -5.55 | -1.35 | -5.55 | 0.29 | -0.14 |
| 2015 | -0.10 | -0.86 | -5.34 | -0.86 | -5.34 | -0.47 | -0.88 |
| 2016 | -0.23 | -0.56 | -4.66 | -0.56 | -4.66 | -0.53 | -0.92 |
| 2017 | -0.19 | -1.49 | -6.22 | -1.49 | -6.22 | -2.26 | -2.74 |
| 2018 | -0.14 | -1.11 | -5.75 | -1.11 | -5.75 | -2.74 | -3.19 |
| 2019 | 0.11 | 0.45 | -3.68 | 0.45 | -3.68 | 1.82 | 1.43 |
| 2020 | 0.31 | 0.43 | -2.20 | 0.43 | -2.20 | 0.24 | -0.06 |
| 2021 | 0.13 | -0.39 | -4.95 | -0.39 | -4.95 | -0.64 | -1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.34

- Top 1% of name-days: 100% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.32% against -0.38%).
- Against the market: long side 0.18% a year (Sharpe 0.25), short side -0.55% (Sharpe -0.57; positive = its names lagged the market); long share -48%. Raw: long 5.52%, short -5.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 96% | -0.36% | -0.53 | 0.24 |
| mid | 23% | -0.09% | -0.14 | 0.25 |
| high | -19% | 0.07% | 0.11 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.038% | -10.0% | 1637 |
| ITCI@2014-01-31 | ITCI | 0.037% | -9.8% | 841 |
| GME@2004-01-02 | GME | 0.034% | -8.9% | 1738 |
| IMMU@2004-01-02 |  | -0.033% | 8.8% | 333 |
| DKS@2004-01-02 | DKS | -0.030% | 7.9% | 1916 |
| PRTA@2012-12-21 | PRTA | -0.029% | 7.7% | 1088 |
| CGNX@2004-01-02 | CGNX | -0.029% | 7.5% | 1916 |
| AMC@2013-12-18 | AMC | 0.027% | -7.1% | 757 |
| ENPH@2012-03-30 | ENPH | 0.027% | -7.1% | 571 |
| PHM@2004-01-02 | PHM | -0.027% | 7.1% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00096 | 193.5% | 0.1857% | -4.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00131 | 121.7% | -0.1591% | 4.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1368% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00078 | 170.8% | 0.1339% | -3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1235% | -3.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00123 | 98.0% | -0.1208% | 3.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00125 | 87.0% | -0.1090% | 2.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00109 | 99.8% | -0.1087% | 2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 130.4% | -0.1085% | 2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00063 | 172.2% | -0.1085% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | 0.16 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **52,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
