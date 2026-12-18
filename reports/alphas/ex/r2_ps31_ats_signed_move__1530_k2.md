# r2_ps31_ats_signed_move__1530_k2

PS31 at 15:30 over day t and t-1, regular-hours trade size on both.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.13 / 1.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.88 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -2.42 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 13.1% |
| cost-model cost a year | 4.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 1.05 |
| residual Sharpe after momentum and reversal | 1.13 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.98 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 0.97 | 0.46 |
| P&L t-stat, gross, unsmoothed | 3.52 | 3.54 |
| Sharpe, gross, best-net half-life | 0.31 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.34 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **1.13** | 0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.09 | 1.13 | 0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.39 | -0.05 | -0.06 | 0.24 | 0.38 | -0.10 | 0.14 | 0.07 | -0.20 | -0.13 | -0.26 | -0.14 | 0.22 | 0.34 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.88 | 1.09 | -10.96% | 12.05% | 95.6% |
| 2 | -4.73 | 0.92 | -6.32% | 7.30% | 57.9% |
| 5 | -3.10 | 0.73 | -4.27% | 5.02% | 39.8% |
| 10 | -2.20 | 0.57 | -3.11% | 3.66% | 29.0% |
| 20 | -1.51 | 0.41 | -2.28% | 2.65% | 21.0% |
| 40 | -0.96 | 0.34 | -1.62% | 1.95% | 15.4% |
| 60 | -0.74 | 0.31 | -1.34% | 1.65% | 13.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.00 | -0.08 | -0.05 | -0.04 | 0.02 | -0.03 | -0.01 | -0.05 | -0.05 | -0.01 | -0.01 | -0.01 | -0.00 | -0.08 | -0.08 | -0.03 | 0.03 | 0.04 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 1.54 | -11.65 | 1.54 | -11.65 | -1.35 | -2.83 |
| 2013 | 0.17 | 2.06 | -11.58 | 2.06 | -11.58 | 0.33 | -1.23 |
| 2014 | -0.18 | -0.57 | -12.89 | -0.57 | -12.89 | -1.09 | -2.42 |
| 2015 | -0.13 | -0.26 | -11.28 | -0.26 | -11.28 | -0.64 | -1.87 |
| 2016 | -0.06 | 0.62 | -10.31 | 0.62 | -10.31 | 0.43 | -0.81 |
| 2017 | 0.30 | 2.67 | -10.03 | 2.67 | -10.03 | 1.35 | 0.10 |
| 2018 | 0.29 | 3.85 | -8.48 | 3.85 | -8.48 | 0.47 | -0.71 |
| 2019 | -0.08 | 0.50 | -11.24 | 0.50 | -11.24 | 0.31 | -0.93 |
| 2020 | -0.19 | -0.58 | -6.86 | -0.58 | -6.86 | 0.77 | 0.11 |
| 2021 | 0.45 | 2.58 | -4.48 | 2.58 | -4.48 | 1.23 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.17% against 1.34%).
- Against the market: long side 0.61% a year (Sharpe 0.75), short side 0.73% (Sharpe 1.06; positive = its names lagged the market); long share 45%. Raw: long 8.49%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 0.80% | 1.03 | 0.34 |
| mid | 29% | 0.39% | 0.52 | 0.34 |
| high | 12% | 0.15% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | -0.033% | -2.4% | 1929 |
| LCI@2004-01-02 | LCI | 0.032% | 2.4% | 1569 |
| GME@2004-01-02 | GME | 0.032% | 2.4% | 2215 |
| GTT@2013-06-17 | GTT | 0.031% | 2.3% | 784 |
| UIS@2004-01-02 | UIS | 0.029% | 2.2% | 2517 |
| OVAS@2013-04-30 | OVAS | -0.028% | -2.1% | 428 |
| PTCT@2013-06-20 | PTCT | -0.028% | -2.1% | 1790 |
| RETA@2016-05-26 | RETA | 0.027% | 2.0% | 802 |
| NTLA@2016-05-06 | NTLA | 0.027% | 2.0% | 1013 |
| PENN@2004-01-02 | PENN | -0.026% | -2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00111 | 193.5% | -0.2148% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00123 | 146.0% | 0.1791% | 1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00102 | 151.2% | 0.1546% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00104 | 124.5% | 0.1299% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00071 | 168.1% | -0.1199% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00088 | 134.8% | 0.1184% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00102 | 108.0% | 0.1105% | 0.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00127 | 85.2% | 0.1081% | 0.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00110 | 95.9% | -0.1053% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00093 | 112.4% | 0.1051% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.02 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **29,108**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
