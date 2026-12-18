# r2_ps14_liq_matched_horizon_rev__p5_21

PS14 main with the lookback pair (Z_5, Z_21).

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.49 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.89 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.91% |
| daily turnover | 10.4% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 1.15% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.62 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.62 |
| residual Sharpe after momentum and reversal | 0.49 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.64 |
| rank IC x 100 | 0.06 | 0.12 |
| IC t-stat | 0.37 | 0.62 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.76 |
| Sharpe, gross, best-net half-life | 0.73 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.16 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.49** | -0.13 | 0.76 | 0.72 |
| unsmoothed (h0) | 0.84 | 0.43 | -0.06 | 0.92 | 0.91 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.36 | 0.01 | -0.12 | 0.07 | 0.25 | -0.38 | -0.48 | -0.10 | -0.32 | 0.21 | 0.30 | 0.22 | 0.22 | -0.07 | 0.55 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.84 | -2.61% | 5.41% | 43.0% |
| 2 | 0.01 | 0.85 | 0.02% | 2.64% | 21.0% |
| 5 | 0.22 | 0.83 | 0.75% | 1.76% | 14.0% |
| 10 | 0.27 | 0.73 | 0.91% | 1.31% | 10.4% |
| 20 | 0.15 | 0.50 | 0.56% | 0.99% | 7.9% |
| 40 | -0.03 | 0.23 | -0.10% | 0.77% | 6.1% |
| 60 | -0.13 | 0.10 | -0.52% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.04 | 0.00 | 0.01 | -0.03 | -0.02 | 0.02 | 0.07 | 0.05 | 0.06 | -0.01 | -0.06 | -0.12 | -0.05 | -0.02 | -0.08 | -0.12 | -0.14 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.65 | 0.05 | 2.04 | -1.24 | 2.05 | 1.34 |
| 2013 | 0.29 | 0.81 | -1.10 | 1.60 | -2.23 | -0.06 | -0.93 |
| 2014 | -0.16 | -0.35 | -1.54 | -0.75 | -3.17 | -0.71 | -1.30 |
| 2015 | -0.69 | -0.65 | -1.72 | -0.39 | -2.56 | -1.01 | -1.51 |
| 2016 | -0.01 | 0.85 | -0.38 | 0.09 | -2.31 | 1.67 | 1.04 |
| 2017 | 0.34 | 1.35 | -0.14 | 1.09 | -1.81 | 0.84 | 0.13 |
| 2018 | -0.06 | 0.68 | -0.77 | 0.98 | -1.76 | 0.06 | -0.60 |
| 2019 | 0.08 | 1.75 | 0.50 | 0.69 | -1.75 | 2.19 | 1.56 |
| 2020 | 0.41 | 1.45 | 1.07 | 1.92 | 1.22 | 1.04 | 0.81 |
| 2021 | 0.13 | 1.42 | 0.71 | 1.09 | -0.22 | 1.62 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.98% against 2.91%).
- Against the market: long side 1.61% a year (Sharpe 0.91), short side 1.30% (Sharpe 0.74; positive = its names lagged the market); long share 55%. Raw: long 9.48%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.56% | 0.47 | 0.34 |
| mid | 39% | 1.15% | 0.86 | 0.33 |
| high | 41% | 1.21% | 0.78 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.028% | 1.0% | 2055 |
| GME@2004-01-02 | GME | -0.028% | -0.9% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.025% | 0.8% | 1742 |
| ICPT@2012-10-11 | ICPT | -0.023% | -0.8% | 2014 |
| AMC@2013-12-18 | AMC | -0.023% | -0.8% | 1491 |
| OSTK@2004-01-02 | OSTK | -0.023% | -0.8% | 2181 |
| VECO@2004-01-02 | VECO | 0.023% | 0.8% | 2517 |
| STRP@2013-08-01 |  | -0.023% | -0.8% | 565 |
| PPC@2009-12-29 | PPC | -0.022% | -0.8% | 2493 |
| MXWL@2004-01-02 | MXWL | -0.022% | -0.7% | 901 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2255% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1744% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1696% | -0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00087 | 193.5% | -0.1680% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00147 | 95.2% | -0.1402% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00114 | 112.4% | -0.1279% | -0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00072 | 168.1% | -0.1213% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1158% | 0.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00149 | 74.6% | 0.1111% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00120 | 92.7% | -0.1109% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.10% against 3.05%).
- Against the market: long side 1.52% a year (Sharpe 0.79), short side 1.53% (Sharpe 0.86; positive = its names lagged the market); long share 50%. Raw: long 9.40%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.70% | 0.57 | 0.34 |
| mid | 38% | 1.14% | 0.80 | 0.34 |
| high | 40% | 1.21% | 0.77 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -1.8% | 2285 |
| CWEI@2004-01-02 |  | -0.032% | -1.1% | 1338 |
| GCO@2004-01-02 | GCO | 0.032% | 1.0% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.028% | -0.9% | 2013 |
| MXWL@2004-01-02 | MXWL | -0.028% | -0.9% | 901 |
| VECO@2004-01-02 | VECO | 0.027% | 0.9% | 2517 |
| BWS@2004-01-02 | CAL | 0.027% | 0.9% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.024% | 0.8% | 1491 |
| PCG@2004-01-02 | PCG | 0.024% | 0.8% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.024% | -0.8% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2117% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00161 | 95.2% | -0.1537% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00114 | 134.8% | -0.1536% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00089 | 171.6% | 0.1523% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00083 | 145.0% | 0.1210% | 0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1181% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00121 | 92.7% | -0.1121% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00092 | 121.7% | 0.1113% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1086% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00076 | 140.1% | 0.1068% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.02 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **5,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
