# r2_pa57_ll_big_small_ind__ctrl_ind_mkt

Control: the industry equal-weighted aggregate (every name scored), ON-t, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 11% / 35% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.65 |
| Sharpe, net, traded one session later | -1.41 |
| Sharpe, net of the cost model ($100M) | -3.86 |
| annual return, net of 5 bps | -2.18% |
| daily turnover | 15.1% |
| cost-model cost a year | 5.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / -0.62% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.94.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.36 |
| residual Sharpe after momentum and reversal | 0.35 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.41 |
| rank IC x 100 | 0.07 | 0.09 |
| IC t-stat | 1.06 | 1.25 |
| P&L t-stat, gross, unsmoothed | 0.73 | 1.17 |
| Sharpe, gross, best-net half-life | -0.02 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.45 | -1.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.35** | -0.02 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.23 | 0.35 | -0.02 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.04 | 0.09 | -0.01 | 0.01 | 0.01 | 0.17 | 0.02 | 0.05 | 0.11 | -0.07 | -0.07 | -0.05 | -0.09 | 0.09 | 0.06 | -1.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.65 | 0.23 | -14.57% | 14.61% | 116.0% |
| 2 | -7.31 | 0.20 | -9.62% | 9.63% | 76.5% |
| 5 | -5.18 | -0.14 | -6.94% | 6.50% | 51.6% |
| 10 | -3.77 | -0.18 | -5.14% | 4.65% | 36.9% |
| 20 | -2.63 | -0.10 | -3.66% | 3.27% | 26.0% |
| 40 | -1.83 | -0.07 | -2.65% | 2.30% | 18.2% |
| 60 | -1.45 | -0.02 | -2.18% | 1.90% | 15.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.01 | -0.02 | 0.03 | -0.09 | 0.03 | -0.07 | -0.09 | -0.06 | 0.01 | 0.04 | -0.06 | -0.20 | 0.03 | 0.08 | 0.05 | -0.01 | -0.02 | 0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -1.36 | -16.18 | -1.36 | -16.18 | 1.18 | -0.64 |
| 2013 | 0.07 | 0.54 | -14.91 | 0.54 | -14.91 | -0.37 | -2.22 |
| 2014 | 0.06 | 0.78 | -13.97 | 0.78 | -13.97 | -0.78 | -2.51 |
| 2015 | 0.08 | 0.79 | -12.75 | 0.79 | -12.75 | -2.12 | -3.51 |
| 2016 | 0.15 | -0.23 | -12.44 | -0.23 | -12.44 | 0.06 | -1.61 |
| 2017 | 0.20 | 0.76 | -13.72 | 0.76 | -13.72 | 1.15 | -0.44 |
| 2018 | 0.13 | 0.45 | -13.68 | 0.45 | -13.68 | 0.47 | -1.26 |
| 2019 | 0.05 | 1.66 | -12.32 | 1.66 | -12.32 | 0.30 | -1.39 |
| 2020 | -0.05 | -0.48 | -6.97 | -0.48 | -6.97 | -0.07 | -0.81 |
| 2021 | 0.18 | 0.37 | -11.24 | 0.37 | -11.24 | 0.02 | -1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: 18% of the gross P&L (11% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.33% against 0.29%).
- Against the market: long side 0.39% a year (Sharpe 0.41), short side -0.09% (Sharpe -0.10; positive = its names lagged the market); long share 132%. Raw: long 8.27%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.03% | 0.04 | 0.33 |
| mid | 37% | 0.11% | 0.14 | 0.33 |
| high | 53% | 0.15% | 0.23 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ERI@2014-09-22 | CZR | 0.028% | 9.8% | 1050 |
| CWEI@2004-01-02 |  | -0.028% | -9.7% | 1338 |
| HNI@2004-01-02 | HNI | 0.028% | 9.5% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.027% | -9.4% | 1824 |
| TLRY@2018-07-19 | TLRY | 0.027% | 9.2% | 460 |
| GEF@2004-01-02 | GEF | 0.026% | 9.1% | 2517 |
| PCG@2004-01-02 | PCG | -0.026% | -9.1% | 2517 |
| PVAC@2016-12-28 | PVAC | 0.025% | 8.6% | 313 |
| YELL@2004-01-02 | YRCW | 0.024% | 8.4% | 1259 |
| GEB@2004-01-02 | INO | 0.024% | 8.4% | 1051 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 230.9% | 0.2337% | 8.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00111 | 146.0% | 0.1621% | 5.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1495% | 5.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00084 | 168.1% | -0.1419% | -4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1233% | 4.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00128 | 88.3% | 0.1131% | 3.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00118 | 96.0% | -0.1129% | -3.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 130.4% | -0.1081% | -3.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00092 | 114.4% | -0.1050% | -3.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00084 | 124.5% | -0.1040% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.00 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **86,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
