# r2_ps11_voltime_rev__z5_same

-Z_5 to t-1 only where the clocks agree (|av_5| <= 0.5) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.03 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.60% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.69 |
| residual Sharpe after momentum and reversal | 0.34 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.70 |
| rank IC x 100 | 0.03 | 0.14 |
| IC t-stat | 0.24 | 0.71 |
| P&L t-stat, gross, unsmoothed | 2.03 | 1.76 |
| Sharpe, gross, best-net half-life | 0.52 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.57 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.34** | 0.01 | 0.89 | 0.95 |
| unsmoothed (h0) | 0.84 | 0.34 | 0.01 | 0.89 | 0.95 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.35 | 0.01 | -0.12 | 0.06 | 0.26 | -0.44 | -0.47 | -0.15 | -0.29 | 0.23 | 0.32 | 0.23 | 0.23 | -0.09 | 0.57 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.84 | -5.64% | 8.26% | 65.6% |
| 2 | -0.61 | 0.76 | -2.07% | 4.43% | 35.1% |
| 5 | -0.25 | 0.72 | -0.87% | 3.09% | 24.5% |
| 10 | -0.04 | 0.68 | -0.15% | 2.29% | 18.2% |
| 20 | -0.01 | 0.52 | -0.04% | 1.69% | 13.4% |
| 40 | -0.09 | 0.29 | -0.36% | 1.26% | 10.0% |
| 60 | -0.17 | 0.15 | -0.70% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.06 | 0.01 | -0.08 | -0.12 | -0.12 | -0.11 | -0.04 | 0.03 | 0.08 | 0.07 | 0.02 | -0.02 | -0.09 | -0.06 | -0.04 | -0.10 | -0.10 | -0.11 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.29 | -3.12 | 2.29 | -3.12 | 1.97 | 1.15 |
| 2013 | 0.42 | 2.97 | -2.96 | 2.97 | -2.96 | 0.12 | -0.87 |
| 2014 | -0.22 | -0.75 | -4.58 | -0.75 | -4.58 | -0.89 | -1.49 |
| 2015 | -0.19 | 0.60 | -2.86 | 0.60 | -2.86 | -1.14 | -1.68 |
| 2016 | -0.49 | -0.69 | -4.20 | -0.69 | -4.20 | 1.71 | 0.96 |
| 2017 | 0.25 | 1.14 | -3.41 | 1.14 | -3.41 | 0.73 | -0.10 |
| 2018 | 0.11 | 0.91 | -3.09 | 0.91 | -3.09 | -0.08 | -0.81 |
| 2019 | -0.53 | -0.65 | -4.40 | -0.65 | -4.40 | 1.98 | 1.26 |
| 2020 | 0.53 | 2.08 | 1.01 | 2.08 | 1.01 | 0.66 | 0.41 |
| 2021 | 0.13 | 0.83 | -1.34 | 0.83 | -1.34 | 1.12 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.83% against 2.87%).
- Against the market: long side 1.66% a year (Sharpe 0.86), short side 1.22% (Sharpe 0.74; positive = its names lagged the market); long share 58%. Raw: long 9.54%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.53% | 0.41 | 0.33 |
| mid | 43% | 1.22% | 0.86 | 0.33 |
| high | 39% | 1.12% | 0.80 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.040% | -1.4% | 2035 |
| CWEI@2004-01-02 | CWEI | -0.030% | -1.1% | 955 |
| ICPT@2012-10-11 | ICPT | -0.030% | -1.0% | 1582 |
| MGNX@2013-10-10 | MGNX | 0.030% | 1.0% | 1410 |
| VRX@2004-01-02 | BHC | 0.028% | 1.0% | 1942 |
| GCO@2004-01-02 | GCO | 0.027% | 0.9% | 2162 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.9% | 1835 |
| HYH@2014-11-03 | AVNS | 0.026% | 0.9% | 1402 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.9% | 702 |
| KOS@2011-05-11 | KOS | -0.025% | -0.9% | 1601 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2402% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1795% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1378% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1344% | 0.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00151 | 88.3% | 0.1338% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00104 | 119.6% | 0.1241% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00110 | 109.7% | 0.1203% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1170% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1078% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00100 | 108.0% | -0.1078% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.02 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **10,082**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
