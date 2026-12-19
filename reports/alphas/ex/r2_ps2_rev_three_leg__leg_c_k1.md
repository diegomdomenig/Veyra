# r2_ps2_rev_three_leg__leg_c_k1

Minus the VWAP -> close leg of t-1 alone (close panel), over sigma_id.

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.28** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.09 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.33 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.46 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.65 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 15.0% |
| cost-model cost a year | 5.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.57% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.01 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.81 | 0.41 |
| residual Sharpe after momentum and reversal | 1.09 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.33 | 1.05 |
| rank IC x 100 | 0.01 | 0.01 |
| IC t-stat | 0.06 | 0.09 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.17 |
| Sharpe, gross, best-net half-life | 0.38 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.28 | **1.09** | -0.04 | 0.52 | 0.54 |
| unsmoothed (h0) | 0.81 | 0.50 | -0.00 | 0.29 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.25 | -0.01 | -0.11 | 0.04 | 0.25 | -0.58 | -0.34 | -0.32 | -0.24 | 0.29 | 0.36 | 0.28 | 0.27 | -0.19 | 0.62 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.66 | 0.81 | -15.15% | 16.75% | 132.9% |
| 2 | -2.46 | 1.28 | -6.56% | 9.73% | 77.2% |
| 5 | -1.23 | 1.27 | -3.28% | 6.43% | 51.1% |
| 10 | -0.69 | 1.12 | -1.83% | 4.54% | 36.1% |
| 20 | -0.44 | 0.83 | -1.19% | 3.19% | 25.3% |
| 40 | -0.34 | 0.54 | -0.98% | 2.27% | 18.0% |
| 60 | -0.34 | 0.38 | -1.00% | 1.89% | 15.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | 0.13 | -0.13 | -0.07 | 0.17 | -0.11 | 0.05 | -0.15 | -0.12 | 0.16 | 0.07 | 0.07 | -0.02 | 0.07 | 0.00 | -0.04 | 0.05 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.86 | -4.27 | 1.85 | -9.80 | 0.97 | 0.20 |
| 2013 | 0.09 | 2.81 | -5.37 | 2.12 | -13.20 | 0.82 | -0.43 |
| 2014 | -0.26 | 0.08 | -5.16 | -0.87 | -11.05 | -0.01 | -1.10 |
| 2015 | 0.38 | 2.60 | -2.34 | 1.45 | -7.41 | -1.02 | -1.70 |
| 2016 | -0.11 | 0.83 | -4.11 | 1.09 | -7.78 | 1.62 | 0.50 |
| 2017 | 0.34 | 1.02 | -5.36 | 1.05 | -11.12 | 0.29 | -0.59 |
| 2018 | 0.25 | 0.57 | -5.61 | 1.47 | -10.13 | -1.04 | -1.88 |
| 2019 | -0.91 | -0.22 | -6.15 | -2.05 | -13.27 | 0.78 | 0.01 |
| 2020 | 0.33 | 2.54 | 0.86 | 1.89 | -1.72 | 0.59 | 0.16 |
| 2021 | -0.43 | 1.03 | -2.21 | 0.21 | -5.45 | 1.11 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.28

- Top 1% of name-days: 74% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 3.40% against 3.42%).
- Against the market: long side 1.91% a year (Sharpe 1.26), short side 1.51% (Sharpe 1.16; positive = its names lagged the market); long share 56%. Raw: long 9.78%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.91% | 0.76 | 0.34 |
| mid | 44% | 1.51% | 1.23 | 0.34 |
| high | 29% | 1.01% | 0.86 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.065% | -1.9% | 2328 |
| CZR@2012-02-08 |  | -0.041% | -1.2% | 1823 |
| PCR@2004-01-02 | TPC | 0.035% | 1.0% | 2517 |
| AIMT@2015-08-06 |  | 0.032% | 0.9% | 936 |
| ALNY@2004-05-28 | ALNY | -0.032% | -0.9% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.031% | 0.9% | 1087 |
| LAZ@2005-05-05 | LAZ | 0.031% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.031% | 0.9% | 2055 |
| MXWL@2004-01-02 | MXWL | -0.029% | -0.8% | 901 |
| GME@2004-01-02 | GME | -0.029% | -0.8% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00196 | 199.7% | -0.3911% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00196 | 171.6% | 0.3361% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00160 | 120.1% | -0.1916% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00051 | 281.1% | -0.1434% | -0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00154 | 92.7% | -0.1430% | -0.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00164 | 84.4% | 0.1383% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1293% | 0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00185 | 67.9% | -0.1257% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00131 | 95.2% | -0.1249% | -0.4% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | -0.00320 | -35.6% | 0.1140% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.81

- Top 1% of name-days: 82% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.78% against 1.85%).
- Against the market: long side 0.91% a year (Sharpe 0.70), short side 0.95% (Sharpe 0.83; positive = its names lagged the market); long share 49%. Raw: long 8.79%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.40% | 0.39 | 0.34 |
| mid | 50% | 0.93% | 0.80 | 0.34 |
| high | 28% | 0.52% | 0.49 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -2.5% | 2285 |
| ALNY@2004-05-28 | ALNY | -0.030% | -1.6% | 2517 |
| RAD@2004-01-02 | RAD | -0.029% | -1.5% | 1488 |
| GIII@2004-01-02 | GIII | 0.027% | 1.5% | 2517 |
| CHRS@2014-11-06 | CHRS | 0.027% | 1.4% | 1491 |
| MHO@2004-01-02 | MHO | -0.027% | -1.4% | 2517 |
| MBI@2004-01-02 | MBI | -0.026% | -1.4% | 2517 |
| CVM@2004-01-02 | CVM | 0.025% | 1.3% | 588 |
| BBBY@2004-01-02 | BBBY | 0.025% | 1.3% | 2496 |
| GBX@2004-01-02 | GBX | 0.025% | 1.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00112 | 281.1% | -0.3138% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1872% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00121 | 134.8% | 0.1635% | 0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00149 | 103.9% | -0.1551% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1531% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00085 | 171.6% | 0.1452% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1416% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 130.4% | -0.1383% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00110 | 124.5% | 0.1373% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00087 | 146.0% | 0.1273% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.08 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **77,933**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
