# r2_ps31_ats_signed_move__1530_t15

__1530_reg with the tick summary's 09:30-15:30 dollars per continuous trade (opening auction out of volume and count) on every day.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.14** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.22 / 1.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.42 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.68 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -2.07 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 11.3% |
| cost-model cost a year | 4.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.14 | 1.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.14 | 1.10 |
| residual Sharpe after momentum and reversal | 1.22 | 1.17 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 1.02 |
| rank IC x 100 | 0.02 | -0.01 |
| IC t-stat | 0.42 | -0.12 |
| P&L t-stat, gross, unsmoothed | 3.63 | 3.66 |
| Sharpe, gross, best-net half-life | 0.26 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.66 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.14 | **1.22** | 0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 1.14 | 1.22 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | 0.37 | -0.03 | -0.05 | 0.20 | 0.43 | -0.08 | 0.17 | 0.10 | -0.23 | -0.15 | -0.27 | -0.16 | 0.23 | 0.35 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.68 | 1.14 | -9.47% | 10.62% | 84.3% |
| 2 | -4.01 | 0.82 | -5.32% | 6.16% | 48.9% |
| 5 | -2.71 | 0.60 | -3.71% | 4.27% | 33.9% |
| 10 | -1.98 | 0.42 | -2.79% | 3.13% | 24.9% |
| 20 | -1.39 | 0.29 | -2.09% | 2.28% | 18.1% |
| 40 | -0.87 | 0.28 | -1.46% | 1.68% | 13.3% |
| 60 | -0.66 | 0.26 | -1.20% | 1.43% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.03 | -0.11 | -0.03 | -0.03 | -0.01 | -0.02 | -0.03 | -0.03 | -0.08 | -0.01 | -0.04 | -0.01 | -0.05 | -0.10 | -0.07 | -0.02 | 0.04 | 0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.08 | -11.32 | 1.08 | -11.32 | -1.48 | -2.77 |
| 2013 | 0.13 | 2.09 | -9.95 | 2.09 | -9.95 | 0.48 | -0.87 |
| 2014 | -0.20 | -0.54 | -11.32 | -0.54 | -11.32 | -0.99 | -2.20 |
| 2015 | -0.07 | 0.74 | -9.36 | 0.74 | -9.36 | -0.54 | -1.64 |
| 2016 | -0.04 | 0.82 | -8.97 | 0.82 | -8.97 | 0.66 | -0.45 |
| 2017 | 0.22 | 2.49 | -8.64 | 2.49 | -8.64 | 1.04 | -0.04 |
| 2018 | 0.13 | 2.60 | -7.87 | 2.60 | -7.87 | 0.51 | -0.50 |
| 2019 | -0.19 | 0.26 | -9.76 | 0.26 | -9.76 | 0.29 | -0.78 |
| 2020 | -0.08 | -0.04 | -5.55 | -0.04 | -5.55 | 0.52 | -0.05 |
| 2021 | 0.41 | 2.75 | -3.58 | 2.75 | -3.58 | 1.08 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.14

- Top 1% of name-days: 75% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.21% against 1.40%).
- Against the market: long side 0.60% a year (Sharpe 0.75), short side 0.80% (Sharpe 1.16; positive = its names lagged the market); long share 43%. Raw: long 8.49%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.77% | 1.02 | 0.34 |
| mid | 24% | 0.33% | 0.45 | 0.34 |
| high | 21% | 0.30% | 0.50 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.042% | 3.0% | 2213 |
| LCI@2004-01-02 | LCI | 0.034% | 2.4% | 1567 |
| GTT@2013-06-17 | GTT | 0.032% | 2.2% | 783 |
| RETA@2016-05-26 | RETA | 0.031% | 2.2% | 801 |
| UNT@2004-01-02 | UNT | -0.030% | -2.1% | 1929 |
| ATRA@2014-10-16 | ATRA | 0.029% | 2.1% | 1538 |
| ICPT@2012-10-11 | ICPT | 0.029% | 2.1% | 1977 |
| CROX@2006-02-08 | CROX | -0.028% | -2.0% | 2517 |
| UIS@2004-01-02 | UIS | 0.026% | 1.9% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.026% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1983% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00122 | 146.0% | 0.1778% | 1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00090 | 151.2% | 0.1366% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1336% | 1.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00131 | 85.2% | 0.1117% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1109% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00111 | 99.8% | -0.1105% | -0.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00111 | 95.9% | -0.1067% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00097 | 108.0% | 0.1051% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00062 | 168.1% | -0.1045% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.00 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **29,304**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
