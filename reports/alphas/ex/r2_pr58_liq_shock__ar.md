# r2_pr58_liq_shock__ar

Minus the change in the Abdi-Ranaldo spread: 21 sessions against the 252 before.

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 14% / 40% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.07 | -0.39 |
| residual Sharpe after momentum and reversal | 0.56 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.26 |
| rank IC x 100 | -0.01 | 0.00 |
| IC t-stat | -0.09 | 0.05 |
| P&L t-stat, gross, unsmoothed | -0.25 | -1.37 |
| Sharpe, gross, best-net half-life | 0.65 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.56** | 0.08 | 0.01 | 0.06 |
| unsmoothed (h0) | -0.07 | -0.40 | 0.04 | 0.15 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | 0.16 | -0.14 | 0.08 | 0.01 | 0.22 | 0.00 | 0.05 | 0.09 | -0.11 | -0.13 | -0.12 | -0.19 | 0.11 | 0.12 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | -0.07 | -3.45% | 3.09% | 24.5% |
| 2 | -1.02 | 0.09 | -1.64% | 1.54% | 12.2% |
| 5 | -0.59 | 0.30 | -0.91% | 1.11% | 8.8% |
| 10 | -0.30 | 0.46 | -0.44% | 0.87% | 6.9% |
| 20 | -0.09 | 0.55 | -0.12% | 0.66% | 5.2% |
| 40 | 0.09 | 0.62 | 0.12% | 0.51% | 4.1% |
| 60 | 0.16 | 0.65 | 0.23% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.02 | 0.02 | 0.05 | 0.06 | 0.10 | 0.07 | 0.07 | 0.04 | 0.04 | 0.05 | 0.07 | 0.08 | 0.11 | 0.11 | 0.10 | 0.10 | 0.07 | 0.07 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.52 | 1.10 | 0.56 | -1.92 | 1.52 | 1.10 |
| 2013 | -0.02 | 0.32 | -0.29 | 0.89 | -2.71 | 0.32 | -0.29 |
| 2014 | 0.03 | 0.05 | -0.59 | 0.51 | -2.44 | 0.05 | -0.59 |
| 2015 | -0.15 | 0.72 | 0.19 | -0.76 | -3.39 | 0.72 | 0.19 |
| 2016 | -0.16 | 0.68 | 0.10 | -1.25 | -3.94 | 0.68 | 0.10 |
| 2017 | 0.03 | -0.40 | -1.00 | -0.37 | -3.46 | -0.40 | -1.00 |
| 2018 | 0.30 | 0.40 | -0.23 | 0.39 | -2.64 | 0.40 | -0.23 |
| 2019 | -0.05 | 1.16 | 0.64 | 0.30 | -2.48 | 1.16 | 0.64 |
| 2020 | 0.06 | 1.71 | 1.36 | 0.18 | -0.73 | 1.71 | 1.36 |
| 2021 | -0.17 | -0.41 | -0.81 | -1.08 | -3.01 | -0.41 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: 106% of the gross P&L (14% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.64% against 0.93%).
- Against the market: long side 0.63% a year (Sharpe 0.54), short side 0.31% (Sharpe 0.37; positive = its names lagged the market); long share 67%. Raw: long 8.48%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.26% | 0.24 | 0.37 |
| mid | 16% | 0.15% | 0.15 | 0.34 |
| high | 56% | 0.52% | 0.77 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.062% | 6.7% | 2517 |
| AVII@2004-01-02 | SRPT | 0.060% | 6.5% | 2328 |
| INHX@2004-06-04 |  | 0.047% | 5.0% | 40 |
| TROX@2012-06-18 | TROX | 0.045% | 4.9% | 1658 |
| ESPR@2013-06-26 | ESPR | 0.043% | 4.6% | 1762 |
| MARA@2014-07-28 | MARA | 0.042% | 4.5% | 251 |
| FVRR@2019-06-13 | FVRR | 0.038% | 4.1% | 379 |
| PBYI@2012-10-19 | PBYI | -0.038% | -4.1% | 1951 |
| MRTX@2013-07-15 | MRTX | 0.037% | 3.9% | 1112 |
| TNDM@2013-11-14 | TNDM | 0.035% | 3.7% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00322 | 140.1% | 0.4507% | 4.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00210 | 199.7% | 0.4188% | 4.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00210 | 145.0% | 0.3038% | 3.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00318 | 87.3% | 0.2780% | 3.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00252 | 85.8% | 0.2162% | 2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00189 | 103.9% | 0.1963% | 2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00163 | 120.1% | 0.1960% | 2.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00220 | 86.9% | 0.1907% | 2.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00222 | 84.4% | 0.1874% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00108 | 170.8% | 0.1847% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -131% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.17% against -0.12%).
- Against the market: long side 0.15% a year (Sharpe 0.12), short side -0.26% (Sharpe -0.28; positive = its names lagged the market); long share -131%. Raw: long 8.02%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 344% | -0.41% | -0.38 | 0.36 |
| mid | -256% | 0.30% | 0.30 | 0.34 |
| high | 11% | -0.01% | -0.02 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.045% | -38.5% | 1595 |
| AVII@2004-01-02 | SRPT | 0.037% | -31.7% | 2328 |
| RH@2012-11-02 | RH | -0.030% | 25.1% | 2055 |
| BBBY@2004-01-02 | BBBY | 0.030% | -25.0% | 2496 |
| GBT@2015-08-12 | GBT | -0.029% | 24.3% | 1300 |
| INSM@2004-01-02 | INSM | -0.029% | 24.2% | 2055 |
| WATT@2014-03-28 | WATT | -0.028% | 23.8% | 669 |
| MARA@2014-07-28 | MARA | 0.028% | -23.8% | 251 |
| BE@2018-07-25 | BE | -0.028% | 23.7% | 547 |
| OSTK@2004-01-02 | OSTK | -0.027% | 23.2% | 2181 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00147 | 199.7% | 0.2939% | -24.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00121 | 193.5% | 0.2346% | -19.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00108 | 170.8% | 0.1848% | -15.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00124 | 140.1% | 0.1743% | -14.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00096 | 168.1% | -0.1613% | 13.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00135 | 103.9% | 0.1400% | -11.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00132 | 96.0% | 0.1269% | -10.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00143 | 85.8% | 0.1223% | -10.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00097 | 121.7% | -0.1181% | 10.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00138 | -84.5% | -0.1166% | 9.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.11 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **36,472**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
