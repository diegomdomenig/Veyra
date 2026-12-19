# r2_pa60_ll_dimson_multilag__agg_ind_mkt

PA60 with the industry aggregate alone (lags 2-4 of the sic2 leave-one-out mean net of market), market + style.

Family PX-A, catalogue idea PA60; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 137% / 15% / 111% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.89 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.89 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -2.59 |
| annual return, net of 5 bps | -2.23% |
| daily turnover | 17.7% |
| cost-model cost a year | 6.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.36% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | 0.02 |
| residual Sharpe after momentum and reversal | 0.13 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.07 |
| rank IC x 100 | -0.08 | -0.02 |
| IC t-stat | -0.65 | -0.13 |
| P&L t-stat, gross, unsmoothed | -0.17 | 0.07 |
| Sharpe, gross, best-net half-life | 0.10 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.89 | -0.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.10 | **0.13** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | -0.05 | -0.04 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.08 | -0.12 | -0.00 | 0.02 | -0.05 | 0.01 | -0.00 | -0.11 | -0.05 | 0.08 | 0.06 | 0.08 | 0.10 | -0.10 | 0.07 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.96 | -0.05 | -16.41% | 16.05% | 127.4% |
| 2 | -4.96 | -0.28 | -11.29% | 10.40% | 82.6% |
| 5 | -3.52 | -0.32 | -8.30% | 7.29% | 57.9% |
| 10 | -2.50 | -0.20 | -6.07% | 5.33% | 42.3% |
| 20 | -1.68 | -0.04 | -4.15% | 3.81% | 30.3% |
| 40 | -1.10 | 0.09 | -2.73% | 2.70% | 21.5% |
| 60 | -0.89 | 0.10 | -2.23% | 2.23% | 17.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.16 | -0.06 | -0.20 | -0.01 | -0.11 | 0.12 | 0.06 | 0.06 | -0.17 | 0.15 | 0.01 | 0.02 | -0.00 | 0.06 | 0.08 | 0.02 | 0.01 | 0.14 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.31 | -1.68 | 0.61 | -10.39 | -0.31 | -1.68 |
| 2013 | -0.45 | 0.19 | -1.25 | -1.05 | -12.97 | 0.19 | -1.25 |
| 2014 | 0.69 | 1.00 | 0.14 | 1.78 | -7.97 | 1.00 | 0.14 |
| 2015 | -0.34 | 0.67 | -0.20 | -0.71 | -9.10 | 0.67 | -0.20 |
| 2016 | -0.35 | 0.17 | -0.73 | -0.92 | -8.23 | 0.17 | -0.73 |
| 2017 | -0.02 | 0.13 | -1.17 | -0.51 | -11.61 | 0.13 | -1.17 |
| 2018 | -0.42 | -0.26 | -1.65 | -1.30 | -9.34 | -0.26 | -1.65 |
| 2019 | -0.51 | 0.39 | -0.63 | -1.02 | -9.63 | 0.39 | -0.63 |
| 2020 | 0.35 | -1.35 | -2.03 | 1.52 | -3.13 | -1.35 | -2.03 |
| 2021 | 0.09 | 0.68 | -0.31 | -0.10 | -7.85 | 0.68 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.10

- Top 1% of name-days: 137% of the gross P&L (15% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.12% against 0.25%).
- Against the market: long side 0.62% a year (Sharpe 0.40), short side -0.36% (Sharpe -0.23; positive = its names lagged the market); long share 241%. Raw: long 8.48%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.02% | -0.01 | 0.33 |
| mid | 55% | 0.14% | 0.12 | 0.33 |
| high | 52% | 0.13% | 0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.102% | 41.0% | 1821 |
| AAOI@2013-09-26 | AAOI | 0.069% | 27.8% | 1423 |
| TTD@2016-09-21 | TTD | 0.061% | 24.7% | 939 |
| FUV@2017-09-21 | FUV | -0.053% | -21.2% | 99 |
| GRWG@2019-12-02 | GRWG | 0.050% | 20.2% | 139 |
| PDC@2004-01-05 | PES | 0.047% | 18.8% | 817 |
| TSLA@2010-06-29 | TSLA | -0.046% | -18.4% | 2509 |
| AXSM@2015-11-19 | AXSM | 0.045% | 18.3% | 564 |
| PFSI@2013-05-09 | PFSI | 0.043% | 17.4% | 454 |
| HZNP@2011-07-28 | HZNP | -0.043% | -17.2% | 1993 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00342 | 295.4% | 1.0104% | 40.7% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00652 | 65.4% | -0.4263% | -17.2% |  |
| 2015-11-06 | TRUE@2014-05-16 | TRUE | -0.01056 | 37.5% | -0.3961% | -16.0% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00950 | 36.0% | -0.3415% | -13.8% |  |
| 2021-08-13 | FUV@2017-09-21 | FUV | 0.01661 | -20.6% | -0.3414% | -13.8% |  |
| 2016-04-19 | AAOI@2013-09-26 | AAOI | -0.01151 | -27.3% | 0.3137% | 12.7% |  |
| 2018-05-11 | TTD@2016-09-21 | TTD | 0.00657 | 43.4% | 0.2852% | 11.5% |  |
| 2021-04-14 | GME@2004-01-02 | GME | 0.01525 | 18.1% | 0.2763% | 11.1% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.00726 | 37.6% | -0.2731% | -11.0% |  |
| 2012-01-13 | TSLA@2010-06-29 | TSLA | 0.01214 | -19.3% | -0.2346% | -9.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: -161% of the gross P&L (11% of the absolute contributions); top 10 names: -154%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.11% against -0.11%).
- Against the market: long side 0.40% a year (Sharpe 0.32), short side -0.51% (Sharpe -0.42; positive = its names lagged the market); long share -367%. Raw: long 8.28%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | -0.08% | -0.08 | 0.33 |
| mid | -19% | 0.02% | 0.02 | 0.33 |
| high | 46% | -0.05% | -0.05 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MBI@2004-01-02 | MBI | 0.035% | -32.3% | 2517 |
| X@2004-01-02 | X | -0.032% | 29.4% | 2517 |
| PENN@2004-01-02 | PENN | 0.030% | -27.1% | 2496 |
| DAKT@2004-01-02 | DAKT | 0.028% | -25.6% | 1531 |
| KBH@2004-01-02 | KBH | -0.028% | 25.5% | 2517 |
| AMBC@2013-05-01 | AMBC | 0.028% | -25.4% | 1799 |
| BYD@2004-01-02 | BYD | 0.028% | -25.3% | 2517 |
| LNC@2004-01-02 | LNC | 0.027% | -24.9% | 2517 |
| CREE@2004-01-02 | WOLF | 0.027% | -24.7% | 2517 |
| CCMP@2004-01-02 | CCMP | 0.026% | -23.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3190% | -29.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00102 | 193.5% | 0.1966% | -18.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00071 | 230.9% | -0.1644% | 15.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00112 | 120.1% | -0.1342% | 12.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00072 | 170.8% | -0.1223% | 11.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00092 | 119.6% | 0.1099% | -10.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00081 | 130.0% | -0.1059% | 9.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00067 | 151.2% | -0.1014% | 9.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00088 | 112.2% | 0.0989% | -9.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00116 | 81.4% | 0.0947% | -8.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.11 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **90,505**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
