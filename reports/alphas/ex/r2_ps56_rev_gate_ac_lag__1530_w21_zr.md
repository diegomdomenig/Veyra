# r2_ps56_rev_gate_ac_lag__1530_w21_zr

__1530_w21 with rho_1 on clip(x/sigma, +-3).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.34** |
| Sharpe, gross, unsmoothed | 2.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.37 / 2.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.46 / 2.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 3.57 |
| IC t-stat (Newey-West, 10 lags) | 10.04 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 10.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.35 |
| Sharpe, net, traded one session later | -1.26 |
| Sharpe, net of the cost model ($100M) | -3.75 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.34 | 1.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.34 | 1.89 |
| residual Sharpe after momentum and reversal | 2.37 | 1.88 |
| Sharpe, gross, returns clipped at ±30% | 2.46 | 1.98 |
| rank IC x 100 | 0.61 | 0.62 |
| IC t-stat | 10.04 | 8.97 |
| P&L t-stat, gross, unsmoothed | 6.86 | 5.83 |
| Sharpe, gross, best-net half-life | 0.71 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.94 | -0.86 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.34 | **2.37** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 2.34 | 2.37 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.09 | 0.03 | -0.01 | 0.02 | 0.09 | -0.27 | -0.13 | -0.08 | -0.19 | 0.04 | 0.09 | 0.01 | 0.02 | -0.03 | 0.13 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.35 | 2.34 | -13.57% | 16.12% | 127.9% |
| 2 | -6.18 | 1.77 | -8.09% | 10.16% | 80.6% |
| 5 | -4.18 | 1.27 | -5.52% | 6.94% | 55.1% |
| 10 | -2.96 | 1.03 | -3.93% | 5.04% | 40.0% |
| 20 | -1.99 | 0.85 | -2.74% | 3.65% | 29.0% |
| 40 | -1.23 | 0.78 | -1.80% | 2.70% | 21.4% |
| 60 | -0.94 | 0.71 | -1.45% | 2.30% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.06 | -0.03 | -0.05 | -0.02 | -0.06 | -0.05 | -0.02 | -0.07 | -0.06 | 0.07 | 0.01 | -0.02 | -0.04 | 0.03 | -0.05 | -0.02 | 0.03 | 0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.73 | -16.60 | 0.73 | -16.60 | 2.36 | 0.38 |
| 2013 | 0.79 | 4.08 | -14.75 | 4.08 | -14.75 | 1.56 | -0.80 |
| 2014 | 0.52 | 1.31 | -14.70 | 1.31 | -14.70 | -0.72 | -2.52 |
| 2015 | 0.83 | 3.17 | -11.11 | 3.17 | -11.11 | 0.98 | -0.65 |
| 2016 | 0.78 | 2.75 | -9.58 | 2.75 | -9.58 | 1.51 | -0.44 |
| 2017 | 0.50 | 0.77 | -16.99 | 0.77 | -16.99 | -0.73 | -2.88 |
| 2018 | 0.51 | 2.16 | -13.81 | 2.16 | -13.81 | 1.80 | -0.09 |
| 2019 | 0.93 | 4.39 | -11.81 | 4.39 | -11.81 | -0.15 | -1.58 |
| 2020 | 0.80 | 3.31 | -5.51 | 3.31 | -5.51 | 1.77 | 0.53 |
| 2021 | 0.14 | 1.09 | -10.27 | 1.09 | -10.27 | -0.62 | -1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.34

- Top 1% of name-days: 16% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 2.46 (return a year 2.86% against 2.80%).
- Against the market: long side 1.12% a year (Sharpe 1.62), short side 1.68% (Sharpe 2.43; positive = its names lagged the market); long share 40%. Raw: long 9.00%, short -6.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.97% | 2.71 | 0.33 |
| mid | 19% | 0.53% | 0.73 | 0.34 |
| high | 11% | 0.30% | 0.51 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | 0.034% | 1.2% | 2517 |
| BAS@2005-12-09 | BAS | 0.032% | 1.1% | 1383 |
| GLNG@2004-01-02 | GLNG | 0.032% | 1.1% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.030% | -1.1% | 1825 |
| IMMU@2004-01-02 |  | -0.029% | -1.0% | 920 |
| ICPT@2012-10-11 | ICPT | -0.028% | -1.0% | 2013 |
| KORS@2011-12-15 | CPRI | 0.027% | 1.0% | 2286 |
| DVAX@2004-02-19 | DVAX | 0.026% | 0.9% | 1029 |
| SCHN@2004-01-02 | SCHN | 0.026% | 0.9% | 2517 |
| CPE@2004-01-02 | CPE | -0.025% | -0.9% | 1426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1623% | -0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00113 | 134.8% | 0.1518% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1433% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00132 | 95.2% | 0.1254% | 0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00085 | 146.0% | 0.1239% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1194% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00104 | 108.0% | -0.1122% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00084 | 124.5% | 0.1051% | 0.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00037 | 281.1% | -0.1045% | -0.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00150 | 67.9% | -0.1016% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.04 | 0.45 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **68,035**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
