# r2_pr37_max_on_vs_id__spread

Rank of minus intraday MAX plus rank of overnight MAX: long gaps, short spikes.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.63 / -0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 587% / 11% / 83% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.77 |
| Sharpe, net, traded one session later | -1.13 |
| Sharpe, net of the cost model ($100M) | -2.00 |
| annual return, net of 5 bps | -1.80% |
| daily turnover | 9.3% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / -0.15% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.14 |
| residual Sharpe after momentum and reversal | -0.63 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.18 |
| rank IC x 100 | 0.04 | 0.13 |
| IC t-stat | 0.47 | 1.35 |
| P&L t-stat, gross, unsmoothed | -0.13 | 0.40 |
| Sharpe, gross, best-net half-life | -0.22 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 | -0.31 |
| best-net half-life | 5 | 60 |
| style R² | 0.23 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **-0.63** | 0.04 | 0.27 | 0.31 |
| unsmoothed (h0) | -0.05 | -0.63 | 0.04 | 0.27 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.16 | 0.01 | -0.14 | 0.08 | 0.09 | 0.08 | -0.39 | -0.05 | -0.03 | 0.09 | 0.17 | 0.13 | 0.15 | -0.01 | 0.23 | -1.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.77 | -0.05 | -3.26% | 2.93% | 23.2% |
| 2 | -1.13 | -0.09 | -1.96% | 1.56% | 12.4% |
| 5 | -1.06 | -0.22 | -1.80% | 1.18% | 9.3% |
| 10 | -1.07 | -0.37 | -1.83% | 0.95% | 7.6% |
| 20 | -1.08 | -0.50 | -1.90% | 0.76% | 6.1% |
| 40 | -1.09 | -0.62 | -1.98% | 0.61% | 4.8% |
| 60 | -1.09 | -0.66 | -2.01% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.07 | 0.06 | 0.08 | 0.04 | 0.03 | -0.01 | -0.02 | -0.00 | 0.01 | -0.02 | -0.05 | -0.05 | -0.04 | -0.04 | -0.06 | -0.05 | -0.06 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.82 | -2.10 | 0.82 | -2.10 | 1.11 | -0.24 |
| 2013 | -0.02 | -1.02 | -4.62 | -1.02 | -4.62 | -1.50 | -3.10 |
| 2014 | 0.10 | -0.66 | -3.44 | -0.66 | -3.44 | -1.56 | -2.83 |
| 2015 | 0.05 | -0.24 | -2.78 | -0.24 | -2.78 | 0.12 | -1.01 |
| 2016 | 0.39 | 0.39 | -1.95 | 0.39 | -1.95 | 0.35 | -0.66 |
| 2017 | 0.22 | 0.08 | -2.69 | 0.08 | -2.69 | -0.79 | -2.10 |
| 2018 | -0.48 | -3.30 | -5.76 | -3.30 | -5.76 | -3.08 | -4.15 |
| 2019 | 0.38 | 1.17 | -1.41 | 1.17 | -1.41 | 0.77 | -0.38 |
| 2020 | -0.51 | -0.05 | -0.87 | -0.05 | -0.87 | -0.26 | -0.69 |
| 2021 | 0.20 | 1.07 | -0.36 | 1.07 | -0.36 | 1.05 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 587% of the gross P&L (11% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against -0.09%).
- Against the market: long side -0.15% a year (Sharpe -0.16), short side 0.07% (Sharpe 0.07; positive = its names lagged the market); long share 186%. Raw: long 7.72%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -251% | 0.22% | 0.24 | 0.34 |
| mid | -11% | 0.01% | 0.01 | 0.34 |
| high | 361% | -0.31% | -0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.035% | 40.6% | 1742 |
| X@2004-01-02 | X | -0.033% | 38.3% | 2517 |
| STMP@2004-01-02 |  | -0.032% | 36.9% | 2469 |
| TGI@2004-01-02 | TGI | 0.031% | -35.7% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.029% | 33.3% | 1951 |
| GME@2004-01-02 | GME | 0.028% | -32.0% | 2285 |
| AAVL@2014-07-31 | ADVM | -0.027% | 31.1% | 650 |
| LL@2007-11-09 | LL | -0.026% | 30.3% | 2075 |
| GLNG@2004-01-02 | GLNG | 0.026% | -30.1% | 2517 |
| BWS@2004-01-02 | CAL | 0.025% | -29.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00082 | 295.4% | -0.2433% | 28.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00086 | 281.1% | -0.2427% | 28.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1988% | 23.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00121 | 121.7% | 0.1469% | -17.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00163 | 85.8% | 0.1402% | -16.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1372% | -15.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00067 | 199.7% | -0.1332% | 15.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00090 | 140.1% | -0.1263% | 14.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 130.4% | -0.1147% | 13.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00091 | 120.1% | -0.1091% | 12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.06 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **18,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
