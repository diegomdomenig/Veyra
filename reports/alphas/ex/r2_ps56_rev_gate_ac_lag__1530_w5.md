# r2_ps56_rev_gate_ac_lag__1530_w5

__1530 with rho_1 over the last 5 sessions (5 pairs, at least 4).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.82 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.18 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 5.91 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 5.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.58 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -2.80 |
| annual return, net of 5 bps | -1.98% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.19% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.65 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.03 | 0.55 |
| residual Sharpe after momentum and reversal | 0.82 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.70 |
| rank IC x 100 | 0.47 | 0.47 |
| IC t-stat | 5.91 | 4.77 |
| P&L t-stat, gross, unsmoothed | 2.72 | 1.60 |
| Sharpe, gross, best-net half-life | 0.25 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.10 | **0.82** | -0.02 | 0.28 | 0.35 |
| unsmoothed (h0) | 1.03 | 0.96 | -0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.25 | -0.02 | -0.09 | 0.07 | 0.15 | -0.56 | -0.32 | -0.25 | -0.25 | 0.23 | 0.28 | 0.18 | 0.20 | -0.13 | 0.49 | -1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.87 | 1.03 | -15.31% | 16.66% | 132.2% |
| 2 | -4.58 | 1.10 | -8.31% | 10.06% | 79.8% |
| 5 | -2.90 | 0.89 | -5.45% | 6.87% | 54.5% |
| 10 | -2.06 | 0.71 | -3.91% | 5.01% | 39.8% |
| 20 | -1.46 | 0.51 | -2.88% | 3.64% | 28.9% |
| 40 | -1.05 | 0.33 | -2.23% | 2.69% | 21.3% |
| 60 | -0.88 | 0.25 | -1.98% | 2.29% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.01 | 0.02 | -0.01 | -0.09 | -0.03 | -0.01 | -0.13 | 0.04 | -0.16 | 0.01 | -0.01 | 0.05 | -0.01 | -0.04 | -0.07 | 0.02 | -0.08 | 0.11 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.81 | -7.55 | -0.17 | -15.87 | 1.90 | 0.38 |
| 2013 | 0.30 | 2.04 | -7.66 | 0.99 | -16.08 | 0.09 | -1.53 |
| 2014 | 0.48 | 0.44 | -7.44 | 0.42 | -13.83 | -0.60 | -1.95 |
| 2015 | 0.85 | 2.32 | -4.99 | 2.75 | -10.40 | -1.02 | -2.10 |
| 2016 | 0.72 | 0.87 | -5.29 | 2.20 | -8.31 | 1.42 | -0.12 |
| 2017 | 0.64 | 1.67 | -7.33 | 1.66 | -13.05 | 0.46 | -1.19 |
| 2018 | 0.37 | 2.30 | -5.32 | 1.65 | -12.85 | -0.56 | -2.01 |
| 2019 | 0.57 | 0.56 | -6.57 | 1.29 | -13.29 | 1.33 | 0.15 |
| 2020 | 0.51 | 1.31 | -1.43 | 0.81 | -4.80 | 0.06 | -0.58 |
| 2021 | 0.11 | -0.12 | -4.98 | -0.08 | -9.74 | 0.22 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.10

- Top 1% of name-days: 29% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 2.06% against 2.00%).
- Against the market: long side 0.99% a year (Sharpe 0.95), short side 1.00% (Sharpe 1.06; positive = its names lagged the market); long share 50%. Raw: long 8.87%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.95% | 1.10 | 0.33 |
| mid | 24% | 0.49% | 0.53 | 0.34 |
| high | 28% | 0.56% | 0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GLNG@2004-01-02 | GLNG | 0.038% | 1.9% | 2517 |
| ALLK@2018-07-19 | ALLK | 0.032% | 1.6% | 610 |
| NAV@2004-01-02 |  | 0.029% | 1.5% | 2394 |
| SYNA@2004-01-02 | SYNA | 0.029% | 1.4% | 2517 |
| GME@2004-01-02 | GME | -0.028% | -1.4% | 2285 |
| ACAD@2004-05-27 | ACAD | -0.026% | -1.3% | 2245 |
| VVI@2004-01-02 | VVI | 0.025% | 1.3% | 2517 |
| BZH@2004-01-02 | BZH | 0.025% | 1.3% | 2307 |
| SSRI@2004-01-02 | SSRM | -0.025% | -1.3% | 2372 |
| CTMX@2015-10-08 | CTMX | 0.024% | 1.2% | 913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00207 | 110.5% | 0.2283% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1878% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00137 | 124.5% | 0.1710% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 130.4% | 0.1656% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1626% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00137 | 112.4% | -0.1540% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1521% | 0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00116 | 119.6% | 0.1383% | 0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1373% | -0.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00150 | -87.3% | -0.1312% | -0.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.67% against 1.60%).
- Against the market: long side 0.57% a year (Sharpe 0.65), short side 1.03% (Sharpe 1.23; positive = its names lagged the market); long share 36%. Raw: long 8.45%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 1.35% | 1.68 | 0.33 |
| mid | 1% | 0.01% | 0.01 | 0.34 |
| high | 15% | 0.24% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | 0.030% | 1.9% | 2517 |
| NAV@2004-01-02 |  | 0.030% | 1.9% | 2390 |
| TMSTw@2014-06-19 | TMST | 0.029% | 1.8% | 1174 |
| VVI@2004-01-02 | VVI | 0.029% | 1.8% | 2517 |
| SCHN@2004-01-02 | SCHN | 0.029% | 1.8% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.028% | 1.8% | 2517 |
| PVAC@2016-12-28 | PVAC | -0.028% | -1.8% | 440 |
| GIII@2004-01-02 | GIII | -0.028% | -1.8% | 2517 |
| DCPH@2017-09-28 | DCPH | 0.027% | 1.7% | 756 |
| AIMT@2015-08-06 |  | 0.027% | 1.7% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00079 | 281.1% | -0.2232% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1792% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00077 | 230.9% | -0.1778% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00083 | 199.7% | -0.1665% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1654% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1461% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00146 | 95.2% | -0.1390% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00081 | 168.1% | -0.1368% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00091 | 134.8% | 0.1227% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00108 | 112.4% | -0.1216% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.26 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **67,839**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
