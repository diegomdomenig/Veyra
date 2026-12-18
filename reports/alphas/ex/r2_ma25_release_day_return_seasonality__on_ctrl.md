# r2_ma25_release_day_return_seasonality__on_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the event morning's overnight residual e_on in place of e (the premium may accrue at the open; the trade is the same)).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.84 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.01 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.36% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.41 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.40 | 0.40 |
| residual Sharpe after momentum and reversal | 0.21 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.51 |
| rank IC x 100 | 0.16 | 0.17 |
| IC t-stat | 2.84 | 2.16 |
| P&L t-stat, gross, unsmoothed | 1.33 | 1.29 |
| Sharpe, gross, best-net half-life | 0.30 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.07 |
| best-net half-life | 60 | 20 |
| style R² | 0.15 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.21** | 0.07 | 0.03 | 0.10 |
| unsmoothed (h0) | 0.40 | 0.21 | 0.07 | 0.03 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | 0.09 | -0.01 | -0.01 | 0.17 | 0.28 | -0.15 | 0.19 | 0.02 | -0.07 | -0.11 | -0.03 | -0.06 | 0.13 | 0.15 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.01 | 0.40 | -4.44% | 4.67% | 37.0% |
| 2 | -0.21 | 0.30 | -0.24% | 0.33% | 2.7% |
| 5 | -0.19 | 0.28 | -0.22% | 0.30% | 2.3% |
| 10 | -0.18 | 0.27 | -0.21% | 0.27% | 2.1% |
| 20 | -0.17 | 0.28 | -0.19% | 0.25% | 2.0% |
| 40 | -0.16 | 0.28 | -0.18% | 0.24% | 1.9% |
| 60 | -0.15 | 0.30 | -0.16% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.13 | 0.09 | 0.11 | 0.15 | 0.19 | 0.12 | 0.05 | 0.14 | 0.06 | 0.11 | 0.15 | 0.12 | 0.11 | 0.13 | 0.16 | 0.15 | 0.16 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.13 | -0.06 | -4.86 | -0.06 | -4.86 | 0.53 | -0.00 |
| 2013 | 0.05 | -0.94 | -6.47 | -0.94 | -6.47 | -1.23 | -1.71 |
| 2014 | 0.14 | -0.03 | -5.47 | -0.03 | -5.47 | 0.04 | -0.52 |
| 2015 | 0.35 | 1.37 | -3.74 | 1.37 | -3.74 | 1.52 | 1.05 |
| 2016 | 0.09 | -0.43 | -4.30 | -0.43 | -4.30 | -0.90 | -1.33 |
| 2017 | 0.30 | 0.51 | -4.38 | 0.51 | -4.38 | -0.38 | -0.88 |
| 2018 | 0.08 | 0.02 | -5.04 | 0.02 | -5.04 | -0.19 | -0.65 |
| 2019 | 0.30 | 1.07 | -4.27 | 1.07 | -4.27 | 1.48 | 1.01 |
| 2020 | 0.16 | 0.81 | -2.07 | 0.81 | -2.07 | 1.08 | 0.70 |
| 2021 | 0.27 | 1.16 | -3.10 | 1.16 | -3.10 | 0.54 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: -71% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.49% against 0.42%).
- Against the market: long side 0.58% a year (Sharpe 0.90), short side -0.17% (Sharpe -0.23; positive = its names lagged the market); long share 141%. Raw: long 5.93%, short -5.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.01% | 0.02 | 0.24 |
| mid | 34% | 0.14% | 0.20 | 0.25 |
| high | 63% | 0.26% | 0.40 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.058% | -14.1% | 1738 |
| TROX@2012-06-18 | TROX | 0.031% | 7.5% | 1017 |
| BCEI@2011-12-15 |  | 0.030% | 7.2% | 957 |
| RUN@2015-08-05 | RUN | -0.030% | -7.1% | 741 |
| ENPH@2012-03-30 | ENPH | 0.029% | 7.0% | 571 |
| LULU@2007-07-30 | LULU | 0.028% | 6.7% | 1916 |
| NVAX@2004-01-02 | NVAX | 0.026% | 6.2% | 750 |
| PLUG@2004-01-02 | PLUG | 0.026% | 6.2% | 286 |
| CREE@2004-01-02 | WOLF | -0.025% | -6.0% | 1916 |
| IMMU@2004-01-02 |  | -0.025% | -6.0% | 457 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2268% | 5.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00150 | 146.0% | 0.2189% | 5.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00131 | 112.2% | -0.1473% | -3.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00149 | 92.7% | -0.1384% | -3.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00128 | 108.0% | -0.1379% | -3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00093 | 145.0% | -0.1344% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1182% | 2.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1160% | 2.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00110 | 103.9% | -0.1145% | -2.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00125 | -87.3% | 0.1092% | 2.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.10 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **53,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
