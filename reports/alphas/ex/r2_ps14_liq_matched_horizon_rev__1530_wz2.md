# r2_ps14_liq_matched_horizon_rev__1530_wz2

-Z_2 at 15:30 times slow.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.53 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.97 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 2.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.94 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.27 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 21.8% |
| cost-model cost a year | 6.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 1.15% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.59 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.64 | 0.19 |
| residual Sharpe after momentum and reversal | 0.53 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.62 |
| rank IC x 100 | 0.38 | 0.41 |
| IC t-stat | 2.61 | 2.29 |
| P&L t-stat, gross, unsmoothed | 1.94 | 0.65 |
| Sharpe, gross, best-net half-life | 0.72 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.11 |
| best-net half-life | 20 | 40 |
| style R² | 0.68 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.94 | **0.53** | -0.01 | 0.79 | 0.74 |
| unsmoothed (h0) | 0.64 | 0.21 | 0.04 | 0.43 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.02 | -0.10 | 0.08 | 0.22 | -0.39 | -0.64 | -0.11 | -0.30 | 0.20 | 0.30 | 0.22 | 0.21 | -0.07 | 0.68 | -1.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.45 | 0.64 | -9.82% | 11.40% | 90.5% |
| 2 | -1.27 | 0.94 | -4.35% | 7.33% | 58.1% |
| 5 | -0.57 | 0.94 | -2.03% | 5.13% | 40.7% |
| 10 | -0.24 | 0.89 | -0.84% | 3.77% | 30.0% |
| 20 | -0.11 | 0.72 | -0.39% | 2.74% | 21.8% |
| 40 | -0.15 | 0.45 | -0.56% | 2.00% | 15.9% |
| 60 | -0.20 | 0.29 | -0.80% | 1.68% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.04 | 0.13 | -0.01 | -0.15 | -0.04 | 0.00 | 0.03 | -0.14 | -0.19 | 0.01 | 0.14 | 0.19 | 0.02 | -0.17 | -0.05 | 0.05 | 0.08 | 0.02 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.32 | -2.52 | 1.16 | -7.00 | 2.29 | 0.93 |
| 2013 | 0.08 | 1.63 | -4.01 | 0.56 | -8.47 | 0.82 | -0.89 |
| 2014 | -0.01 | -0.60 | -4.10 | -1.30 | -7.99 | -0.53 | -1.62 |
| 2015 | 0.70 | 1.14 | -2.29 | 1.27 | -4.83 | -1.01 | -1.97 |
| 2016 | 0.85 | 1.26 | -1.93 | 2.16 | -3.11 | 1.68 | 0.46 |
| 2017 | 0.68 | 1.42 | -2.87 | 1.64 | -5.66 | 0.70 | -0.63 |
| 2018 | 0.53 | 1.65 | -2.06 | 1.70 | -5.03 | 0.03 | -1.13 |
| 2019 | -0.05 | -0.65 | -3.90 | -1.19 | -7.30 | 1.96 | 0.74 |
| 2020 | 0.67 | 2.01 | 1.06 | 1.07 | -0.70 | 1.11 | 0.74 |
| 2021 | 0.09 | 0.32 | -1.46 | 0.16 | -3.18 | 1.08 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.94

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.27% against 3.22%).
- Against the market: long side 1.62% a year (Sharpe 0.92), short side 1.60% (Sharpe 0.80; positive = its names lagged the market); long share 50%. Raw: long 9.50%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 1.40% | 1.05 | 0.35 |
| mid | 31% | 1.00% | 0.74 | 0.33 |
| high | 25% | 0.82% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOLI@2008-08-01 | HOLI | 0.037% | 1.1% | 2390 |
| GME@2004-01-02 | GME | -0.034% | -1.0% | 2285 |
| MBI@2004-01-02 | MBI | -0.024% | -0.7% | 2517 |
| GCO@2004-01-02 | GCO | 0.024% | 0.7% | 2517 |
| WERN@2004-01-02 | WERN | 0.024% | 0.7% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.023% | -0.7% | 2014 |
| FIZ@2004-01-02 | FIZZ | -0.022% | -0.7% | 1347 |
| LGF@2004-01-02 | LGF.A | -0.022% | -0.7% | 2496 |
| ACHC@2011-11-01 | ACHC | 0.022% | 0.7% | 2266 |
| KAMNA@2004-01-02 | KAMN | 0.021% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00062 | 281.1% | -0.1737% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00127 | 110.5% | 0.1407% | 0.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00149 | 71.5% | 0.1061% | 0.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00045 | 230.9% | -0.1033% | -0.3% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00204 | -48.7% | -0.0992% | -0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00104 | 89.7% | -0.0929% | -0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00105 | -87.3% | -0.0915% | -0.3% | yes |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00142 | -62.3% | -0.0887% | -0.3% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00150 | -58.4% | -0.0874% | -0.3% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00130 | 66.0% | 0.0859% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: -24% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.85% against 1.83%).
- Against the market: long side 0.74% a year (Sharpe 0.49), short side 1.09% (Sharpe 0.62; positive = its names lagged the market); long share 40%. Raw: long 8.62%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 1.53% | 1.28 | 0.35 |
| mid | 16% | 0.29% | 0.23 | 0.32 |
| high | 1% | 0.02% | 0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | -2.1% | 2285 |
| HOLI@2008-08-01 | HOLI | 0.033% | 1.8% | 2390 |
| HNI@2004-01-02 | HNI | 0.028% | 1.5% | 2517 |
| SGEN@2004-01-02 | SGEN | -0.027% | -1.5% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.026% | -1.4% | 2013 |
| SKYW@2004-01-02 | SKYW | 0.025% | 1.4% | 2517 |
| WERN@2004-01-02 | WERN | 0.025% | 1.4% | 2517 |
| MBI@2004-01-02 | MBI | -0.023% | -1.3% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.023% | 1.3% | 1911 |
| WATT@2014-03-28 | WATT | 0.023% | 1.2% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1923% | -1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00062 | 281.1% | -0.1754% | -1.0% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00134 | 80.4% | 0.1076% | 0.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00112 | 92.6% | 0.1039% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00089 | 103.9% | -0.0928% | -0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00078 | 110.5% | 0.0858% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00049 | 168.1% | 0.0822% | 0.5% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00131 | 61.6% | -0.0806% | -0.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00110 | 71.5% | 0.0787% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00060 | 124.5% | 0.0747% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.25 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **10,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
