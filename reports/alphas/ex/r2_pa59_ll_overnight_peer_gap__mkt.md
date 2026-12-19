# r2_pa59_ll_overnight_peer_gap__mkt

PA59 (ON-t) neutralised to market + style.

Family PX-A, catalogue idea PA59; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -76% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 3.75 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.40 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.79 |
| annual return, net of 5 bps | -2.02% |
| daily turnover | 12.9% |
| cost-model cost a year | 4.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / 0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.90.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.24 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.40 | 0.21 |
| residual Sharpe after momentum and reversal | 0.36 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.27 |
| rank IC x 100 | 0.42 | 0.43 |
| IC t-stat | 3.75 | 3.12 |
| P&L t-stat, gross, unsmoothed | 1.19 | 0.69 |
| Sharpe, gross, best-net half-life | -0.05 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.53 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.36** | -0.01 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.36 | -0.01 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.14 | -0.18 | -0.02 | 0.02 | -0.09 | -0.63 | -0.12 | -0.36 | -0.15 | 0.32 | 0.36 | 0.30 | 0.32 | -0.28 | 0.53 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.40 | 0.40 | -15.81% | 16.41% | 130.2% |
| 2 | -4.20 | 0.12 | -9.47% | 9.49% | 75.3% |
| 5 | -2.89 | -0.07 | -6.60% | 6.19% | 49.1% |
| 10 | -2.04 | -0.09 | -4.77% | 4.30% | 34.1% |
| 20 | -1.36 | -0.08 | -3.37% | 2.93% | 23.3% |
| 40 | -0.90 | -0.07 | -2.44% | 2.00% | 15.9% |
| 60 | -0.71 | -0.05 | -2.02% | 1.62% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.03 | 0.02 | 0.08 | -0.13 | -0.13 | -0.19 | -0.10 | -0.01 | 0.01 | -0.11 | -0.05 | 0.03 | 0.11 | -0.31 | -0.08 | -0.07 | 0.02 | -0.02 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -1.05 | -15.39 | -1.05 | -15.39 | 1.35 | 0.28 |
| 2013 | 0.26 | -0.59 | -15.91 | -0.59 | -15.91 | -0.45 | -1.63 |
| 2014 | 0.68 | 0.23 | -9.05 | 0.23 | -9.05 | 0.09 | -0.80 |
| 2015 | 0.81 | 0.69 | -8.27 | 0.69 | -8.27 | -0.53 | -1.03 |
| 2016 | 0.70 | 1.16 | -6.37 | 1.16 | -6.37 | 1.86 | 1.15 |
| 2017 | 0.70 | 1.81 | -8.52 | 1.81 | -8.52 | 0.38 | -0.59 |
| 2018 | 0.21 | 0.40 | -9.37 | 0.40 | -9.37 | 2.35 | 1.21 |
| 2019 | 0.31 | 0.50 | -8.83 | 0.50 | -8.83 | 0.65 | -0.15 |
| 2020 | 0.78 | 0.40 | -3.58 | 0.40 | -3.58 | -1.75 | -2.15 |
| 2021 | -0.12 | -0.07 | -7.49 | -0.07 | -7.49 | -1.23 | -1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: -76% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.92% against 0.85%).
- Against the market: long side 0.29% a year (Sharpe 0.26), short side 0.55% (Sharpe 0.47; positive = its names lagged the market); long share 35%. Raw: long 8.18%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.20% | 0.19 | 0.34 |
| mid | 29% | 0.25% | 0.22 | 0.33 |
| high | 47% | 0.40% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WATT@2014-03-28 | WATT | 0.035% | 4.1% | 542 |
| OMER@2009-10-08 | OMER | -0.033% | -3.9% | 1614 |
| ACAD@2004-05-27 | ACAD | -0.030% | -3.6% | 2112 |
| BLUE@2013-06-19 | BLUE | 0.030% | 3.5% | 1740 |
| SKX@2004-01-02 | SKX | -0.029% | -3.4% | 2514 |
| ZGNX@2010-11-23 | ZGNX | 0.028% | 3.3% | 1446 |
| PCG@2004-01-02 | PCG | -0.027% | -3.2% | 2517 |
| CSIQ@2006-11-09 | CSIQ | 0.026% | 3.0% | 2013 |
| PTLA@2013-05-22 | PTLA | -0.026% | -3.0% | 1229 |
| SSYS@2004-01-02 | SSYS | 0.025% | 2.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00125 | 172.2% | 0.2156% | 2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00106 | 193.5% | -0.2060% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00099 | 170.8% | -0.1692% | -2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00130 | 124.5% | 0.1619% | 1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1532% | 1.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00116 | 108.0% | 0.1253% | 1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00124 | 99.8% | 0.1238% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00071 | 171.6% | 0.1214% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00090 | 120.1% | 0.1083% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00082 | 130.0% | -0.1072% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.32 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **87,327**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
