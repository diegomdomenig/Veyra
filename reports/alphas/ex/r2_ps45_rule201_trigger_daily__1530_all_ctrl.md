# r2_ps45_rule201_trigger_daily__1530_all_ctrl

Control: +1 for every name whose 09:30-15:30 low is 7% or more below the close of t-1 (the same large falls, no threshold split), held 1 session.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.85 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.38 / -0.89 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.36 / -1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -573% / 25% / -90% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0128 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.52 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.90% |
| daily turnover | 8.9% |
| cost-model cost a year | 5.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.03% / 0.49% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | 0.02 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.85 | -0.77 |
| residual Sharpe after momentum and reversal | -0.38 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.36 | -0.16 |
| rank IC x 100 | 0.76 | 0.16 |
| IC t-stat | 3.04 | 0.96 |
| P&L t-stat, gross, unsmoothed | -2.52 | -2.33 |
| Sharpe, gross, best-net half-life | -0.10 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.08 |
| best-net half-life | 40 | 60 |
| style R² | 0.41 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.10 | **-0.38** | -0.03 | 0.45 | 0.12 |
| unsmoothed (h0) | -0.85 | -0.89 | 0.03 | 0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.44 | -0.16 | -0.04 | 0.39 | 0.02 | -0.30 | -0.03 | -0.18 | 0.08 | 0.09 | -0.12 | 0.00 | 0.03 | 0.41 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.79 | -0.85 | -24.82% | 17.01% | 135.0% |
| 2 | -1.73 | -0.62 | -8.78% | 5.38% | 42.7% |
| 5 | -1.02 | -0.35 | -4.86% | 2.93% | 23.3% |
| 10 | -0.65 | -0.19 | -3.12% | 1.95% | 15.4% |
| 20 | -0.44 | -0.10 | -2.16% | 1.41% | 11.2% |
| 40 | -0.38 | -0.10 | -1.90% | 1.13% | 8.9% |
| 60 | -0.38 | -0.13 | -1.93% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.65 | 0.60 | 0.62 | 0.41 | 0.83 | 0.70 | 0.57 | 0.66 | 0.74 | 0.70 | 0.99 | 0.74 | 0.46 | 0.66 | 0.87 | 0.63 | 0.75 | 0.73 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.59 | 0.14 | -0.11 | -2.54 | -4.85 | 0.07 | -0.12 |
| 2013 | 0.70 | -0.74 | -1.25 | -2.43 | -4.52 | -0.62 | -1.05 |
| 2014 | 0.52 | -1.35 | -1.64 | -1.54 | -3.38 | -1.08 | -1.32 |
| 2015 | 1.48 | -1.11 | -1.45 | -3.46 | -5.70 | -0.98 | -1.27 |
| 2016 | -1.41 | 1.19 | 0.78 | 0.74 | -0.59 | 1.04 | 0.73 |
| 2017 | 0.40 | -0.19 | -0.76 | -1.75 | -3.77 | -0.14 | -0.57 |
| 2018 | 0.71 | 0.38 | -0.16 | 1.86 | -0.27 | -0.24 | -0.64 |
| 2019 | 0.65 | -0.26 | -0.79 | -0.29 | -2.66 | -0.06 | -0.48 |
| 2020 | 1.25 | 0.80 | 0.50 | -1.09 | -3.33 | 1.05 | 0.78 |
| 2021 | 1.72 | -0.20 | -0.42 | 0.61 | -1.14 | -0.38 | -0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.10

- Top 1% of name-days: -573% of the gross P&L (25% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -1.58% against -0.50%).
- Against the market: long side -1.12% a year (Sharpe -0.22), short side 0.61% (Sharpe 0.36; positive = its names lagged the market); long share 218%. Raw: long 6.74%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | -0.33% | -0.18 | 0.34 |
| mid | 40% | -0.20% | -0.07 | 0.35 |
| high | -7% | 0.03% | 0.01 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.397% | -79.0% | 2328 |
| BVSN@2004-01-02 | BVSN | -0.244% | 48.5% | 231 |
| INHX@2004-06-04 |  | 0.209% | -41.5% | 40 |
| APPY@2007-08-28 | RIOT | -0.188% | 37.4% | 439 |
| PBYI@2012-10-19 | PBYI | 0.145% | -28.8% | 1951 |
| SPWRA@2008-09-30 | SPWR | 0.140% | -27.8% | 2331 |
| BCEI@2011-12-15 |  | -0.128% | 25.3% | 1590 |
| CWEI@2004-01-02 |  | 0.124% | -24.6% | 1340 |
| ROSG@2007-02-27 | ROSG | -0.108% | 21.5% | 63 |
| BLNK@2018-02-14 | BLNK | 0.106% | -21.0% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02459 | 199.7% | 4.9113% | -97.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01516 | 140.1% | 2.1240% | -42.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00438 | 295.4% | 1.2933% | -25.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00915 | 95.9% | 0.8782% | -17.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00790 | 109.7% | 0.8663% | -17.2% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | 0.01902 | 41.2% | 0.7832% | -15.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.01011 | 76.3% | 0.7718% | -15.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00514 | 145.0% | 0.7447% | -14.8% |  |
| 2018-01-03 | APPY@2007-08-28 | RIOT | 0.05178 | -12.7% | -0.6569% | 13.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00794 | -81.2% | -0.6447% | 12.8% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.85

- Top 1% of name-days: 72% of the gross P&L (51% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -1.16 (return a year -9.10% against -7.56%).
- Against the market: long side -9.66% a year (Sharpe -0.98), short side 2.12% (Sharpe 0.65; positive = its names lagged the market); long share 128%. Raw: long -1.63%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -2.09% | -0.41 | 0.35 |
| mid | 38% | -2.89% | -0.50 | 0.34 |
| high | 34% | -2.58% | -0.70 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSRO@2012-06-28 |  | 0.861% | -11.4% | 1366 |
| CCXI@2012-02-08 | CCXI | 0.358% | -4.7% | 478 |
| UNXLD@2010-12-10 | UNXL | 0.336% | -4.4% | 380 |
| WATT@2014-03-28 | WATT | 0.302% | -4.0% | 663 |
| ZLC@2004-01-02 |  | 0.269% | -3.6% | 237 |
| AVII@2004-01-02 | SRPT | 0.266% | -3.5% | 2280 |
| OVAS@2013-04-30 | OVAS | -0.262% | 3.5% | 458 |
| EROS@2013-11-13 | EROS | -0.260% | 3.4% | 953 |
| KMRT@2004-01-02 | SHLD | -0.259% | 3.4% | 1447 |
| ESPR@2013-06-26 | ESPR | 0.257% | -3.4% | 1747 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.09025 | 108.0% | 9.7473% | -12.9% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.07427 | 53.7% | 3.9892% | -5.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.03575 | 96.0% | 3.4309% | -4.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01599 | 199.7% | 3.1947% | -4.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.03208 | 83.4% | 2.6754% | -3.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.02919 | 74.1% | 2.1646% | -2.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.01829 | 109.7% | 2.0063% | -2.7% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | 0.06863 | 28.3% | 1.9439% | -2.6% |  |
| 2016-09-19 | NVAX@2004-01-02 | NVAX | 0.11758 | 15.5% | 1.8229% | -2.4% |  |
| 2013-07-09 | XXIA@2004-01-02 | XXIA | 0.09108 | -19.4% | -1.7661% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.93 | 0.68 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **46,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
