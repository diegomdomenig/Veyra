# r2_ps31_ats_signed_move__1530_reg

PS31 at 15:30 over day t, t-1, t-2 with the 09:30-15:30 trade size on every day.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.27 / 1.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.58 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 11.4% |
| cost-model cost a year | 4.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 1.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.21 | 1.16 |
| residual Sharpe after momentum and reversal | 1.27 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 1.08 |
| rank IC x 100 | 0.05 | 0.02 |
| IC t-stat | 0.94 | 0.34 |
| P&L t-stat, gross, unsmoothed | 3.92 | 3.90 |
| Sharpe, gross, best-net half-life | 0.26 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.21 | **1.27** | 0.00 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.21 | 1.27 | 0.00 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.39 | -0.03 | -0.06 | 0.23 | 0.42 | -0.09 | 0.17 | 0.09 | -0.23 | -0.15 | -0.27 | -0.16 | 0.24 | 0.36 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.58 | 1.21 | -9.39% | 10.64% | 84.5% |
| 2 | -3.90 | 0.91 | -5.20% | 6.17% | 49.0% |
| 5 | -2.59 | 0.69 | -3.58% | 4.28% | 34.0% |
| 10 | -1.88 | 0.51 | -2.67% | 3.14% | 24.9% |
| 20 | -1.32 | 0.35 | -2.01% | 2.28% | 18.1% |
| 40 | -0.85 | 0.29 | -1.44% | 1.68% | 13.4% |
| 60 | -0.66 | 0.26 | -1.21% | 1.43% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.01 | -0.09 | -0.03 | -0.02 | 0.01 | -0.01 | -0.03 | -0.03 | -0.06 | -0.00 | -0.03 | -0.00 | -0.03 | -0.09 | -0.08 | -0.02 | 0.03 | 0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.15 | -10.86 | 1.15 | -10.86 | -1.47 | -2.76 |
| 2013 | 0.20 | 2.10 | -9.88 | 2.10 | -9.88 | 0.67 | -0.70 |
| 2014 | -0.17 | -0.42 | -11.23 | -0.42 | -11.23 | -1.22 | -2.40 |
| 2015 | -0.06 | 0.66 | -9.36 | 0.66 | -9.36 | -0.48 | -1.56 |
| 2016 | -0.03 | 0.74 | -9.01 | 0.74 | -9.01 | 0.49 | -0.61 |
| 2017 | 0.25 | 2.55 | -8.56 | 2.55 | -8.56 | 1.12 | 0.03 |
| 2018 | 0.19 | 3.08 | -7.61 | 3.08 | -7.61 | 0.40 | -0.62 |
| 2019 | -0.17 | 0.40 | -9.91 | 0.40 | -9.91 | 0.15 | -0.91 |
| 2020 | -0.09 | -0.07 | -5.54 | -0.07 | -5.54 | 0.63 | 0.06 |
| 2021 | 0.46 | 2.89 | -3.37 | 2.89 | -3.37 | 1.17 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.21

- Top 1% of name-days: 71% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.30% against 1.50%).
- Against the market: long side 0.65% a year (Sharpe 0.80), short side 0.85% (Sharpe 1.24; positive = its names lagged the market); long share 43%. Raw: long 8.53%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.79% | 1.01 | 0.34 |
| mid | 26% | 0.39% | 0.52 | 0.34 |
| high | 22% | 0.33% | 0.54 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.044% | 3.0% | 2213 |
| GTT@2013-06-17 | GTT | 0.035% | 2.3% | 783 |
| LCI@2004-01-02 | LCI | 0.032% | 2.1% | 1567 |
| UNT@2004-01-02 | UNT | -0.032% | -2.1% | 1929 |
| RETA@2016-05-26 | RETA | 0.030% | 2.0% | 801 |
| UIS@2004-01-02 | UIS | 0.028% | 1.9% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.027% | 1.8% | 1936 |
| CROX@2006-02-08 | CROX | -0.027% | -1.8% | 2517 |
| SEAS@2013-04-19 | SEAS | -0.025% | -1.7% | 1896 |
| CPS@2013-10-17 | CPS | 0.025% | 1.7% | 1392 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2071% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00124 | 146.0% | 0.1806% | 1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00098 | 151.2% | 0.1476% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00106 | 124.5% | 0.1322% | 0.9% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00132 | 85.2% | 0.1123% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00083 | 134.8% | 0.1118% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00100 | 109.7% | 0.1100% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00110 | 99.8% | -0.1099% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00101 | 108.0% | 0.1096% | 0.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00111 | 95.9% | -0.1061% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.02 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **29,178**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
