# r2_pr3_ivol_term_structure__rel

As the main one on industry-relative log returns (the old ivol's basis).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.15 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.11 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -297% / 13% / -829% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | -0.02 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.20 | -0.17 |
| residual Sharpe after momentum and reversal | -0.15 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.06 |
| rank IC x 100 | 0.07 | 0.10 |
| IC t-stat | 0.91 | 1.26 |
| P&L t-stat, gross, unsmoothed | -0.60 | -0.55 |
| Sharpe, gross, best-net half-life | -0.09 | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.51 |
| best-net half-life | 60 | 40 |
| style R² | 0.48 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.02 | **-0.15** | 0.13 | -0.00 | 0.11 |
| unsmoothed (h0) | -0.20 | -0.32 | 0.09 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.12 | 0.38 | -0.09 | 0.01 | 0.32 | 0.37 | -0.01 | 0.23 | -0.20 | -0.33 | -0.35 | -0.38 | -0.37 | 0.30 | 0.48 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.94 | -0.20 | -2.82% | 2.27% | 18.0% |
| 2 | -1.25 | -0.18 | -1.88% | 1.36% | 10.8% |
| 5 | -0.90 | -0.08 | -1.44% | 1.06% | 8.4% |
| 10 | -0.66 | -0.02 | -1.15% | 0.86% | 6.8% |
| 20 | -0.53 | -0.05 | -1.00% | 0.66% | 5.2% |
| 40 | -0.45 | -0.07 | -0.90% | 0.51% | 4.0% |
| 60 | -0.43 | -0.09 | -0.88% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.03 | 0.01 | 0.04 | 0.06 | 0.05 | 0.04 | 0.04 | 0.03 | 0.02 | -0.00 | -0.02 | -0.01 | 0.01 | -0.02 | -0.02 | -0.03 | -0.04 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.60 | -1.58 | -0.05 | -2.51 | -1.26 | -1.79 |
| 2013 | 0.17 | -0.35 | -1.37 | 0.01 | -2.39 | 0.05 | -0.49 |
| 2014 | 0.09 | 0.39 | -0.51 | -0.18 | -2.30 | 0.60 | 0.07 |
| 2015 | -0.00 | 0.07 | -0.55 | -0.73 | -2.42 | 0.50 | 0.20 |
| 2016 | 0.16 | -1.40 | -2.04 | -1.41 | -3.20 | -1.63 | -1.92 |
| 2017 | 0.36 | 0.41 | -0.47 | 1.03 | -1.35 | -0.12 | -0.65 |
| 2018 | -0.02 | 0.76 | -0.07 | -0.46 | -2.63 | 0.90 | 0.49 |
| 2019 | -0.01 | -0.21 | -1.08 | -0.86 | -2.98 | -0.29 | -0.75 |
| 2020 | 0.37 | 0.83 | 0.47 | 0.96 | -0.06 | 0.84 | 0.63 |
| 2021 | -0.48 | -0.67 | -1.15 | -0.98 | -2.45 | -0.97 | -1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.02

- Top 1% of name-days: -297% of the gross P&L (13% of the absolute contributions); top 10 names: -829%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.18% against -0.04%).
- Against the market: long side 0.51% a year (Sharpe 0.48), short side -0.50% (Sharpe -0.52; positive = its names lagged the market); long share 8884%. Raw: long 8.34%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 735% | -0.32% | -0.35 | 0.33 |
| mid | -80% | 0.03% | 0.04 | 0.33 |
| high | -556% | 0.24% | 0.29 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.058% | -135.3% | 985 |
| STRP@2013-08-01 |  | 0.041% | -94.7% | 367 |
| DXCM@2005-04-14 | DXCM | 0.038% | -87.1% | 2445 |
| ABMD@2004-01-02 | ABMD | 0.036% | -84.1% | 2516 |
| OMI@2004-01-02 | OMI | 0.034% | -78.4% | 2367 |
| GDOT@2010-07-22 | GDOT | 0.032% | -74.1% | 2425 |
| ALNY@2004-05-28 | ALNY | 0.030% | -70.3% | 2517 |
| AVII@2004-01-02 | SRPT | 0.030% | -68.9% | 2130 |
| ENPH@2012-03-30 | ENPH | 0.029% | -68.1% | 791 |
| ISIS@2004-01-02 | IONS | 0.029% | -68.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00191 | 151.2% | 0.2886% | -66.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00143 | 170.8% | -0.2443% | 56.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00160 | 145.0% | 0.2315% | -53.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00125 | 172.2% | -0.2146% | 49.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00156 | 112.4% | 0.1750% | -40.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00143 | 119.6% | -0.1705% | 39.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00168 | 98.0% | 0.1643% | -38.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00192 | 84.4% | 0.1620% | -37.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00130 | 121.7% | -0.1584% | 36.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00163 | 96.0% | 0.1560% | -36.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 159% of the gross P&L (12% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.35% against -0.30%).
- Against the market: long side 0.33% a year (Sharpe 0.38), short side -0.60% (Sharpe -0.68; positive = its names lagged the market); long share -124%. Raw: long 8.18%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 180% | -0.53% | -0.63 | 0.33 |
| mid | -48% | 0.14% | 0.17 | 0.33 |
| high | -32% | 0.09% | 0.12 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.053% | -17.7% | 985 |
| OSTK@2004-01-02 | OSTK | -0.036% | 12.2% | 2181 |
| ACAD@2004-05-27 | ACAD | 0.036% | -12.2% | 2047 |
| DXCM@2005-04-14 | DXCM | 0.034% | -11.5% | 2445 |
| NVDA@2004-01-02 | NVDA | 0.031% | -10.3% | 2517 |
| CRC@2014-12-01 | CRC | -0.031% | 10.3% | 745 |
| KPTI@2013-11-06 | KPTI | 0.029% | -9.9% | 1501 |
| ABMD@2004-01-02 | ABMD | 0.028% | -9.5% | 2516 |
| CCXI@2012-02-08 | CCXI | 0.028% | -9.4% | 285 |
| RCII@2004-01-02 | RCII | -0.026% | 8.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00129 | 170.8% | -0.2197% | 7.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00118 | 172.2% | -0.2031% | 6.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00135 | 145.0% | 0.1950% | -6.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1887% | 6.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00112 | 151.2% | 0.1687% | -5.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1496% | 5.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00121 | 121.7% | -0.1474% | 5.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00119 | 119.6% | -0.1421% | 4.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00133 | 98.0% | 0.1305% | -4.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00197 | 64.9% | 0.1280% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.17 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **6,456**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
