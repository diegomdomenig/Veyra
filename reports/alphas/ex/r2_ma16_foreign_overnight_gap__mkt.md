# r2_ma16_foreign_overnight_gap__mkt

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: main with the un-demeaned exposures B, market (and style) neutral, so industries with foreign exposure can lag too.

Family MA, catalogue idea MA16; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.24 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.10 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 117% / 12% / -21% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.59 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -2.03 |
| annual return, net of 5 bps | -2.24% |
| daily turnover | 14.3% |
| cost-model cost a year | 5.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.06% / -0.26% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.82.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.28 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | -0.03 | 0.28 |
| residual Sharpe after momentum and reversal | 0.24 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.25 |
| rank IC x 100 | -0.02 | 0.09 |
| IC t-stat | -0.14 | 0.57 |
| P&L t-stat, gross, unsmoothed | -0.10 | 0.85 |
| Sharpe, gross, best-net half-life | -0.07 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.11 | **0.24** | 0.02 | -0.12 | 0.05 |
| unsmoothed (h0) | -0.03 | 0.01 | -0.00 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | 0.06 | 0.00 | 0.00 | -0.02 | 0.20 | 0.20 | 0.11 | 0.00 | -0.09 | -0.21 | -0.21 | -0.18 | 0.09 | 0.14 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.74 | -0.03 | -16.24% | 15.91% | 126.3% |
| 2 | -4.12 | -0.03 | -10.37% | 10.06% | 79.8% |
| 5 | -2.59 | 0.11 | -6.68% | 6.71% | 53.2% |
| 10 | -1.80 | 0.08 | -4.74% | 4.69% | 37.2% |
| 20 | -1.29 | -0.01 | -3.48% | 3.22% | 25.5% |
| 40 | -0.95 | -0.05 | -2.61% | 2.21% | 17.6% |
| 60 | -0.82 | -0.07 | -2.24% | 1.80% | 14.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.15 | -0.18 | -0.04 | 0.08 | 0.15 | -0.04 | 0.17 | 0.04 | 0.15 | 0.10 | -0.12 | 0.04 | -0.20 | 0.02 | 0.19 | -0.01 | -0.01 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.63 | -2.81 | 0.28 | -8.40 | 0.31 | -0.56 |
| 2013 | -0.05 | -1.03 | -5.64 | -0.40 | -12.59 | 0.02 | -1.54 |
| 2014 | -0.64 | -0.63 | -4.35 | -1.21 | -9.50 | 0.46 | -0.51 |
| 2015 | -0.25 | -0.07 | -3.08 | -0.88 | -7.98 | -1.05 | -1.90 |
| 2016 | 0.53 | -0.98 | -3.45 | 0.65 | -5.20 | -1.13 | -2.09 |
| 2017 | -0.12 | -0.17 | -3.33 | -0.30 | -7.90 | -1.00 | -1.78 |
| 2018 | -0.11 | -0.49 | -3.57 | -0.28 | -7.55 | -0.35 | -1.14 |
| 2019 | 0.97 | -0.15 | -3.02 | 1.09 | -5.84 | -2.15 | -3.00 |
| 2020 | 0.46 | 1.80 | 0.22 | 1.48 | -2.72 | 1.73 | 1.34 |
| 2021 | -0.90 | 0.40 | -2.02 | -2.23 | -8.58 | 0.53 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.11

- Top 1% of name-days: 117% of the gross P&L (12% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.24% against 0.28%).
- Against the market: long side 0.45% a year (Sharpe 0.29), short side -0.18% (Sharpe -0.11; positive = its names lagged the market); long share 165%. Raw: long 8.32%, short -8.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.12% | 0.12 | 0.32 |
| mid | 17% | 0.05% | 0.04 | 0.32 |
| high | 40% | 0.11% | 0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLF@2004-01-02 | CLF | 0.052% | 18.8% | 2223 |
| ALGT@2006-12-08 | ALGT | -0.037% | -13.4% | 2517 |
| HA@2004-01-02 | HA | -0.035% | -12.6% | 2370 |
| LCC@2005-09-27 | AAL | -0.035% | -12.6% | 2516 |
| OMI@2004-01-02 | OMI | -0.035% | -12.6% | 2367 |
| LAYN@2004-01-02 | LAYN | 0.034% | 12.2% | 965 |
| LGF@2004-01-02 | LGF.A | -0.032% | -11.7% | 1068 |
| GDOT@2010-07-22 | GDOT | -0.032% | -11.4% | 2307 |
| MTDR@2012-02-02 | MTDR | 0.031% | 11.2% | 1677 |
| CRR@2004-01-02 | CRR | 0.030% | 10.9% | 1721 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00590 | -41.2% | 0.2430% | 8.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00135 | 146.0% | 0.1977% | 7.1% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | 0.00439 | 30.8% | 0.1352% | 4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1305% | 4.7% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | 0.00222 | -57.2% | -0.1271% | -4.6% |  |
| 2015-11-03 | BCEI@2011-12-15 | BCEI | -0.00452 | 26.8% | -0.1210% | -4.4% |  |
| 2016-09-07 | RTRX@2014-01-10 | RTRX | -0.00409 | 27.5% | -0.1126% | -4.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00157 | 71.5% | -0.1120% | -4.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00065 | 172.2% | 0.1116% | 4.0% |  |
| 2020-04-09 | MCFT@2015-07-17 | MCFT | 0.00346 | 31.8% | 0.1101% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.03

- Top 1% of name-days: -150% of the gross P&L (11% of the absolute contributions); top 10 names: 139%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.18% against -0.08%).
- Against the market: long side 0.10% a year (Sharpe 0.07), short side -0.18% (Sharpe -0.12; positive = its names lagged the market); long share -125%. Raw: long 7.98%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 170% | -0.14% | -0.14 | 0.32 |
| mid | -39% | 0.03% | 0.03 | 0.33 |
| high | -31% | 0.02% | 0.02 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BWS@2004-01-02 | CAL | 0.048% | -59.1% | 2517 |
| THC@2004-01-02 | THC | -0.036% | 44.2% | 2472 |
| VRTV@2014-07-02 | VRTV | -0.034% | 42.6% | 624 |
| ZUMZ@2005-05-06 | ZUMZ | 0.034% | -42.0% | 2517 |
| CHGG@2013-11-13 | CHGG | -0.034% | 41.8% | 816 |
| CENX@2004-01-02 | CENX | 0.033% | -40.5% | 1972 |
| MAT@2004-01-02 | MAT | -0.032% | 39.5% | 2517 |
| OMI@2004-01-02 | OMI | -0.031% | 38.6% | 2367 |
| OCN@2004-01-02 | OCN | -0.030% | 37.3% | 1125 |
| CROX@2006-02-08 | CROX | -0.030% | 36.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00109 | 171.6% | 0.1867% | -23.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1539% | 19.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00100 | 151.2% | 0.1505% | -18.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00116 | 112.4% | 0.1299% | -16.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1281% | 15.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1229% | -15.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00132 | 92.7% | -0.1221% | 15.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00080 | 134.8% | 0.1082% | -13.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00095 | 103.9% | -0.0985% | 12.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00145 | 67.9% | 0.0985% | -12.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.03 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **33,196**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
