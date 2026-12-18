# r2_pr20_semibeta_spread__mc5_corr_mm

As __mc_corr_mm, formed every 5 sessions (weekly) instead of 21.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 80% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.37% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.30 |
| residual Sharpe after momentum and reversal | 0.68 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.25 |
| rank IC x 100 | 0.02 | -0.17 |
| IC t-stat | 0.34 | -1.83 |
| P&L t-stat, gross, unsmoothed | 1.67 | 0.94 |
| Sharpe, gross, best-net half-life | 0.46 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.08 |
| best-net half-life | 10 | 10 |
| style R² | 0.18 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.68** | -0.06 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.53 | 0.68 | -0.06 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.16 | -0.11 | 0.01 | 0.03 | 0.08 | -0.20 | 0.10 | 0.12 | 0.03 | 0.01 | -0.09 | 0.04 | -0.09 | -0.03 | 0.18 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.53 | -0.03% | 0.55% | 4.4% |
| 2 | 0.02 | 0.50 | 0.03% | 0.43% | 3.4% |
| 5 | 0.04 | 0.47 | 0.06% | 0.37% | 2.9% |
| 10 | 0.06 | 0.46 | 0.08% | 0.33% | 2.7% |
| 20 | 0.04 | 0.43 | 0.06% | 0.31% | 2.4% |
| 40 | -0.04 | 0.33 | -0.06% | 0.29% | 2.3% |
| 60 | -0.12 | 0.24 | -0.18% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.03 | 0.02 | 0.02 | 0.03 | 0.03 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.73 | 0.12 | 0.73 | 0.12 | 0.55 | 0.11 |
| 2013 | 0.06 | 0.12 | -0.51 | 0.12 | -0.51 | 0.12 | -0.33 |
| 2014 | 0.04 | 0.79 | 0.18 | 0.79 | 0.18 | 0.76 | 0.32 |
| 2015 | 0.34 | 2.46 | 1.88 | 2.46 | 1.88 | 2.54 | 2.11 |
| 2016 | -0.05 | 0.46 | -0.06 | 0.46 | -0.06 | 0.40 | 0.00 |
| 2017 | -0.09 | -0.66 | -1.30 | -0.66 | -1.30 | -0.42 | -0.87 |
| 2018 | 0.14 | 1.30 | 0.65 | 1.30 | 0.65 | 1.24 | 0.77 |
| 2019 | -0.42 | -1.56 | -2.23 | -1.56 | -2.23 | -1.28 | -1.76 |
| 2020 | 0.12 | 1.07 | 0.67 | 1.07 | 0.67 | 0.88 | 0.56 |
| 2021 | -0.22 | 0.11 | -0.44 | 0.11 | -0.44 | -0.31 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: 80% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.75% against 0.77%).
- Against the market: long side 0.32% a year (Sharpe 0.34), short side 0.48% (Sharpe 0.47; positive = its names lagged the market); long share 40%. Raw: long 8.16%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.40% | 0.46 | 0.34 |
| mid | 2% | 0.02% | 0.02 | 0.34 |
| high | 45% | 0.35% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.051% | 6.6% | 2475 |
| NVAX@2004-01-02 | NVAX | -0.043% | -5.5% | 985 |
| NFLX@2004-01-02 | NFLX | 0.040% | 5.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.039% | 5.0% | 2331 |
| AKN@2004-11-24 | AKRX | -0.036% | -4.7% | 1761 |
| DVAX@2004-02-19 | DVAX | 0.035% | 4.5% | 1029 |
| TDOC@2015-07-01 | TDOC | -0.031% | -4.0% | 1342 |
| KRA@2009-12-17 | KRA | -0.030% | -3.9% | 2517 |
| FIZ@2004-01-02 | FIZZ | -0.030% | -3.8% | 1471 |
| HIBB@2004-01-02 | HIBB | 0.029% | 3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00154 | 168.1% | -0.2583% | -3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00127 | 199.7% | -0.2532% | -3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2400% | -3.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00080 | 295.4% | 0.2361% | 3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1899% | -2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00134 | 130.0% | -0.1742% | -2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00132 | 121.7% | -0.1605% | -2.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00139 | 103.9% | -0.1447% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1441% | -1.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00126 | 110.5% | -0.1391% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | -0.02 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **12,000**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
