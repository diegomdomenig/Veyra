# r2_pa60_ll_dimson_multilag__mkt

PA60 (industry + cluster, lags 2-4) neutralised to market + style: keeps the industry-level catch-up bet.

Family PX-A, catalogue idea PA60; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.07** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.04 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.06 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 316% / 15% / -47% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.37 |
| Sharpe, net, traded one session later | -1.17 |
| Sharpe, net of the cost model ($100M) | -2.99 |
| annual return, net of 5 bps | -2.70% |
| daily turnover | 17.9% |
| cost-model cost a year | 6.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.07 | -0.01 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.04 |
| residual Sharpe after momentum and reversal | -0.04 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | -0.02 |
| rank IC x 100 | -0.06 | -0.01 |
| IC t-stat | -0.63 | -0.10 |
| P&L t-stat, gross, unsmoothed | -0.47 | -0.14 |
| Sharpe, gross, best-net half-life | -0.08 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.17 | -0.88 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.07 | **-0.04** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.14 | -0.15 | -0.03 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | -0.13 | 0.00 | 0.02 | -0.09 | -0.01 | -0.01 | -0.08 | -0.06 | 0.06 | 0.03 | 0.06 | 0.05 | -0.07 | 0.06 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.09 | -0.14 | -16.70% | 16.19% | 128.5% |
| 2 | -5.61 | -0.44 | -11.49% | 10.34% | 82.1% |
| 5 | -3.88 | -0.45 | -8.43% | 7.20% | 57.2% |
| 10 | -2.80 | -0.33 | -6.25% | 5.26% | 41.8% |
| 20 | -1.97 | -0.20 | -4.47% | 3.77% | 29.9% |
| 40 | -1.37 | -0.07 | -3.12% | 2.71% | 21.5% |
| 60 | -1.17 | -0.08 | -2.70% | 2.26% | 17.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.12 | -0.03 | -0.12 | 0.02 | -0.08 | 0.13 | 0.02 | 0.08 | -0.14 | 0.13 | 0.01 | 0.02 | -0.08 | 0.03 | 0.10 | 0.04 | -0.02 | 0.17 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.72 | -1.04 | 0.21 | -11.57 | 0.60 | -0.84 |
| 2013 | -0.25 | -0.35 | -2.13 | -0.82 | -14.23 | -0.32 | -1.79 |
| 2014 | 0.53 | 1.23 | 0.13 | 1.91 | -9.07 | 1.19 | 0.23 |
| 2015 | -0.32 | 0.82 | -0.36 | -1.04 | -11.17 | 0.97 | 0.01 |
| 2016 | -0.12 | -0.60 | -1.78 | -0.36 | -9.13 | -0.74 | -1.75 |
| 2017 | 0.01 | -1.72 | -3.43 | -0.36 | -12.53 | -1.31 | -2.78 |
| 2018 | -0.29 | -0.22 | -2.10 | -1.31 | -9.87 | -0.32 | -1.89 |
| 2019 | -0.57 | 0.81 | -0.62 | -1.74 | -11.73 | 0.81 | -0.35 |
| 2020 | 0.21 | -1.27 | -2.11 | 1.07 | -4.09 | -1.32 | -2.04 |
| 2021 | 0.06 | 0.03 | -1.29 | -0.01 | -8.90 | -0.17 | -1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.07

- Top 1% of name-days: 316% of the gross P&L (15% of the absolute contributions); top 10 names: -47%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.13% against -0.16%).
- Against the market: long side 0.28% a year (Sharpe 0.20), short side -0.44% (Sharpe -0.30; positive = its names lagged the market); long share -189%. Raw: long 8.15%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | -0.02% | -0.02 | 0.32 |
| mid | 43% | -0.07% | -0.07 | 0.33 |
| high | 46% | -0.07% | -0.07 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | -0.091% | 56.6% | 2282 |
| RAD@2004-01-02 | RAD | 0.066% | -40.7% | 1199 |
| SIG@2004-11-16 | SIG | 0.058% | -35.8% | 2517 |
| CVT@2013-08-09 |  | -0.055% | 34.0% | 160 |
| AXSM@2015-11-19 | AXSM | 0.053% | -33.0% | 559 |
| INSM@2004-01-02 | INSM | 0.050% | -31.2% | 1904 |
| GME@2004-01-02 | GME | -0.049% | 30.2% | 2151 |
| PFSI@2013-05-09 | PFSI | 0.046% | -28.7% | 454 |
| ETSY@2015-04-16 | ETSY | -0.042% | 25.7% | 1314 |
| EXAS@2004-01-02 | EXAS | 0.039% | -24.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00912 | 65.4% | -0.5963% | 37.0% |  |
| 2019-12-19 | RAD@2004-01-02 | RAD | 0.01219 | 42.3% | 0.5158% | -32.0% |  |
| 2014-06-18 | INSM@2004-01-02 | INSM | 0.01093 | 42.6% | 0.4661% | -28.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00186 | 168.1% | 0.3127% | -19.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00092 | 295.4% | -0.2732% | 17.0% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.00722 | 37.6% | -0.2719% | 16.9% |  |
| 2019-10-29 | DBD@2004-01-02 | DBD | 0.00747 | -29.6% | -0.2209% | 13.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00166 | 130.0% | -0.2153% | 13.4% |  |
| 2016-04-19 | AAOI@2013-09-26 | AAOI | 0.00748 | -27.3% | -0.2038% | 12.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00261 | 70.5% | 0.1840% | -11.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: -39% of the gross P&L (11% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.24% against -0.26%).
- Against the market: long side 0.13% a year (Sharpe 0.11), short side -0.39% (Sharpe -0.34; positive = its names lagged the market); long share -49%. Raw: long 8.01%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | 0.10% | 0.12 | 0.32 |
| mid | 70% | -0.18% | -0.23 | 0.32 |
| high | 69% | -0.18% | -0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.037% | 14.2% | 2517 |
| PENN@2004-01-02 | PENN | 0.033% | -12.4% | 2496 |
| CCMP@2004-01-02 | CCMP | 0.031% | -11.8% | 2517 |
| AMBC@2013-05-01 | AMBC | 0.030% | -11.4% | 1799 |
| CREE@2004-01-02 | WOLF | 0.029% | -11.2% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.028% | -10.7% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.027% | -10.5% | 1613 |
| AVII@2004-01-02 | SRPT | -0.027% | 10.2% | 2146 |
| BYD@2004-01-02 | BYD | 0.027% | -10.2% | 2514 |
| TEN@2004-01-02 | TEN | 0.027% | -10.1% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00099 | 295.4% | 0.2920% | -11.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00129 | 170.8% | -0.2209% | 8.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1645% | -6.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00125 | 120.1% | -0.1502% | 5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1480% | 5.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00078 | 146.0% | -0.1134% | 4.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00068 | 151.2% | -0.1032% | 3.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00121 | 78.7% | -0.0950% | 3.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00070 | 130.0% | -0.0910% | 3.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00083 | 106.0% | -0.0882% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.14 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **90,351**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
