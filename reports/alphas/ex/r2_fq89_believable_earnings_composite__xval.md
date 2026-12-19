# r2_fq89_believable_earnings_composite__xval

Rank of the composite less its daily fit on the rank of the old value composite (FQ66's like-for-like rebuild: book, earnings, CFO, sales to price, EBIT / EV): believable earnings at equal valuation.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 11% / 66% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 4.80 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | -0.06 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | -0.08 |
| residual Sharpe after momentum and reversal | 0.31 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.05 |
| rank IC x 100 | 0.40 | 0.71 |
| IC t-stat | 4.80 | 4.25 |
| P&L t-stat, gross, unsmoothed | 0.79 | -0.23 |
| Sharpe, gross, best-net half-life | 0.25 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.31** | 0.04 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.28 | 0.31 | 0.04 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | -0.26 | 0.00 | 0.03 | -0.24 | 0.09 | 0.14 | 0.08 | 0.11 | 0.06 | -0.16 | 0.26 | -0.03 | -0.08 | 0.24 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.28 | -0.25% | 0.42% | 3.4% |
| 2 | -0.17 | 0.22 | -0.25% | 0.32% | 2.5% |
| 5 | -0.17 | 0.19 | -0.26% | 0.29% | 2.3% |
| 10 | -0.19 | 0.17 | -0.27% | 0.28% | 2.2% |
| 20 | -0.19 | 0.16 | -0.28% | 0.26% | 2.1% |
| 40 | -0.14 | 0.22 | -0.20% | 0.26% | 2.0% |
| 60 | -0.10 | 0.25 | -0.15% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.39 | 0.39 | 0.38 | 0.38 | 0.38 | 0.38 | 0.38 | 0.38 | 0.37 | 0.37 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | -0.16 | -0.67 | -0.16 | -0.67 | -0.31 | -0.71 |
| 2013 | 0.20 | -0.89 | -1.45 | -0.89 | -1.45 | -0.71 | -1.13 |
| 2014 | 0.47 | -0.44 | -0.98 | -0.44 | -0.98 | -0.71 | -1.13 |
| 2015 | 0.67 | 1.63 | 1.13 | 1.63 | 1.13 | 1.86 | 1.46 |
| 2016 | 0.22 | 0.77 | 0.29 | 0.77 | 0.29 | 0.49 | 0.11 |
| 2017 | 0.43 | -0.03 | -0.54 | -0.03 | -0.54 | -0.37 | -0.75 |
| 2018 | 0.79 | 1.99 | 1.54 | 1.99 | 1.54 | 1.80 | 1.44 |
| 2019 | 0.16 | -0.69 | -1.21 | -0.69 | -1.21 | -0.97 | -1.35 |
| 2020 | -0.19 | -1.34 | -1.71 | -1.34 | -1.71 | -0.84 | -1.14 |
| 2021 | 1.00 | 2.07 | 1.68 | 2.07 | 1.68 | 2.06 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -80% of the gross P&L (11% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.57% against 0.42%).
- Against the market: long side 0.44% a year (Sharpe 0.40), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 104%. Raw: long 8.32%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 158% | 0.66% | 0.81 | 0.32 |
| mid | 7% | 0.03% | 0.04 | 0.33 |
| high | -65% | -0.27% | -0.36 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.059% | 14.1% | 2517 |
| UBNT@2011-10-14 | UI | 0.055% | 13.0% | 2307 |
| TSLA@2010-06-29 | TSLA | -0.054% | -12.7% | 2478 |
| STRP@2013-08-01 |  | 0.051% | 12.1% | 565 |
| MANH@2004-01-02 | MANH | 0.046% | 10.9% | 2480 |
| MED@2004-01-02 | MED | 0.043% | 10.2% | 2465 |
| ALNY@2004-05-28 | ALNY | -0.041% | -9.8% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.040% | 9.5% | 695 |
| FTNT@2009-11-18 | FTNT | 0.039% | 9.4% | 2456 |
| PLNT@2015-08-06 | PLNT | 0.038% | 9.0% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00152 | 146.0% | 0.2223% | 5.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00126 | 151.2% | 0.1909% | 4.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1711% | -4.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00146 | 108.3% | 0.1577% | 3.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00213 | 70.5% | 0.1505% | 3.6% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00209 | -69.2% | -0.1443% | -3.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00121 | 110.5% | -0.1332% | -3.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00091 | 145.0% | -0.1314% | -3.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00100 | 121.7% | -0.1218% | -2.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00132 | -89.9% | 0.1187% | 2.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.44 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **89,903**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
