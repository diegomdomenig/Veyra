# r2_ma25_release_day_return_seasonality__n12_ctrl

Release-day return seasonality: on the eve of a scheduled macro event (FOMC statement, payrolls, CPI), the stock's mean residual return on past events of the same kind (the same stocks win on each event day of a kind), held over the event session: control: the same score on the eves of sessions with no macro calendar event of any kind (the last 12 events of each kind (at least 8)).

Family MA, catalogue idea MA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.30 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.02 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 995% / 11% / -264% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.23 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.33 |
| residual Sharpe after momentum and reversal | -0.30 | -0.36 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.19 |
| rank IC x 100 | 0.14 | 0.17 |
| IC t-stat | 1.72 | 1.68 |
| P&L t-stat, gross, unsmoothed | -0.53 | -1.11 |
| Sharpe, gross, best-net half-life | -0.02 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.01 | **-0.30** | 0.21 | -0.01 | 0.40 |
| unsmoothed (h0) | -0.16 | -0.35 | 0.17 | -0.04 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.15 | 0.07 | -0.07 | 0.04 | 0.56 | -0.02 | 0.27 | 0.13 | -0.21 | -0.23 | -0.16 | -0.18 | 0.19 | 0.35 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.64 | -0.16 | -5.15% | 4.74% | 37.6% |
| 2 | -0.49 | -0.05 | -0.75% | 0.42% | 3.3% |
| 5 | -0.43 | -0.03 | -0.66% | 0.36% | 2.9% |
| 10 | -0.39 | -0.02 | -0.60% | 0.32% | 2.5% |
| 20 | -0.37 | -0.01 | -0.56% | 0.29% | 2.3% |
| 40 | -0.37 | -0.02 | -0.55% | 0.27% | 2.1% |
| 60 | -0.36 | -0.02 | -0.54% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.17 | 0.15 | 0.10 | 0.11 | 0.19 | 0.14 | 0.08 | 0.08 | 0.14 | 0.10 | 0.12 | 0.09 | 0.15 | 0.10 | 0.13 | 0.17 | 0.15 | 0.17 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.52 | 1.09 | 1.16 | -3.20 | 1.22 | 0.83 |
| 2013 | -0.05 | -0.91 | -1.43 | 0.06 | -4.97 | -1.05 | -1.52 |
| 2014 | 0.06 | -0.24 | -0.76 | -0.92 | -5.77 | -0.29 | -0.77 |
| 2015 | 0.10 | 0.35 | -0.09 | 0.53 | -4.10 | 0.44 | -0.00 |
| 2016 | -0.21 | -1.82 | -2.19 | -2.00 | -5.78 | -1.61 | -1.98 |
| 2017 | 0.44 | 0.39 | 0.07 | 0.57 | -2.57 | -0.05 | -0.39 |
| 2018 | 0.27 | 0.50 | 0.16 | -0.07 | -3.51 | 0.68 | 0.35 |
| 2019 | -0.29 | -0.71 | -1.00 | -0.93 | -3.93 | -0.22 | -0.50 |
| 2020 | 0.38 | -0.38 | -0.68 | -0.79 | -3.10 | -0.38 | -0.66 |
| 2021 | 0.47 | 1.18 | 0.86 | 1.29 | -2.35 | 0.88 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.01

- Top 1% of name-days: 995% of the gross P&L (11% of the absolute contributions); top 10 names: -264%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.02%).
- Against the market: long side 0.40% a year (Sharpe 0.48), short side -0.42% (Sharpe -0.45; positive = its names lagged the market); long share -2016%. Raw: long 8.27%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1300% | -0.28% | -0.33 | 0.32 |
| mid | 143% | -0.03% | -0.04 | 0.33 |
| high | -1343% | 0.29% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | -0.032% | 149.2% | 1428 |
| PRTA@2012-12-21 | PRTA | -0.032% | 147.1% | 1756 |
| ARIA@2004-01-02 |  | 0.032% | -146.3% | 1257 |
| BOOT@2014-10-30 | BOOT | 0.030% | -140.3% | 1316 |
| CTRN@2005-05-18 | CTRN | 0.030% | -138.1% | 2517 |
| ADPT@2014-06-25 | ADPT | 0.030% | -138.0% | 290 |
| MED@2004-01-02 | MED | 0.028% | -129.4% | 2517 |
| IMGN@2004-01-02 | IMGN | -0.028% | 128.6% | 1508 |
| SPWRA@2008-09-30 | SPWR | -0.027% | 126.9% | 2331 |
| NTLA@2016-05-06 | NTLA | 0.027% | -124.2% | 902 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00116 | 193.5% | 0.2245% | -103.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00118 | 172.2% | 0.2038% | -94.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1909% | 88.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00095 | 168.1% | 0.1603% | -74.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00110 | 121.7% | -0.1335% | 61.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00117 | 106.0% | 0.1235% | -57.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00159 | 76.3% | 0.1214% | -56.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00119 | 96.0% | -0.1140% | 52.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00142 | 71.6% | 0.1014% | -46.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00123 | 78.7% | -0.0965% | 44.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 161% of the gross P&L (11% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.25% against -0.22%).
- Against the market: long side 0.16% a year (Sharpe 0.22), short side -0.38% (Sharpe -0.46; positive = its names lagged the market); long share -72%. Raw: long 5.50%, short -5.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | -0.20% | -0.27 | 0.25 |
| mid | 62% | -0.14% | -0.18 | 0.25 |
| high | -52% | 0.12% | 0.16 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | -0.040% | 17.8% | 1089 |
| PRTA@2012-12-21 | PRTA | -0.039% | 17.5% | 1336 |
| ITCI@2014-01-31 | ITCI | 0.031% | -13.8% | 1101 |
| BOOT@2014-10-30 | BOOT | 0.026% | -11.6% | 997 |
| DRNA@2014-01-30 |  | -0.025% | 11.3% | 461 |
| ALKS@2004-01-02 | ALKS | -0.025% | 11.0% | 1916 |
| DPLO@2014-10-10 | DPLO | -0.023% | 10.5% | 590 |
| AXSM@2015-11-19 | AXSM | 0.023% | -10.4% | 413 |
| BOFI@2005-03-15 | AX | -0.023% | 10.2% | 1482 |
| PETD@2004-01-02 | PDCE | -0.023% | 10.1% | 1916 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00126 | 193.5% | 0.2433% | -10.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00113 | 172.2% | 0.1952% | -8.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00106 | 171.6% | -0.1814% | 8.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00092 | 168.1% | 0.1547% | -6.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00122 | 106.0% | 0.1295% | -5.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00159 | 76.3% | 0.1213% | -5.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.00168 | 71.6% | 0.1201% | -5.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00153 | 70.5% | 0.1082% | -4.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00088 | 121.7% | -0.1076% | 4.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00100 | -89.9% | 0.0901% | -4.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.23 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **52,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
