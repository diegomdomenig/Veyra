# r2_fc1_growth_accel_sur__op

Operating-income acceleration: g = SD4(op income) / assets[4], (g - g[1]) standardised by its own previous 8 quarters; held 60 sessions from the 10-Q (FC1 c).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.20 / -0.33 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.07 / -0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1884% / 13% / -31% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.47% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | 0.12 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.19 | -0.11 |
| residual Sharpe after momentum and reversal | -0.20 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | 0.13 |
| rank IC x 100 | 0.14 | 0.17 |
| IC t-stat | 1.95 | 2.24 |
| P&L t-stat, gross, unsmoothed | -0.66 | -0.37 |
| Sharpe, gross, best-net half-life | -0.04 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.29 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.03 | **-0.20** | 0.14 | -0.00 | 0.17 |
| unsmoothed (h0) | -0.19 | -0.33 | 0.09 | 0.01 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.10 | -0.02 | 0.01 | -0.00 | -0.10 | 0.45 | -0.06 | 0.05 | 0.17 | -0.16 | -0.14 | -0.13 | -0.02 | 0.14 | 0.29 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | -0.19 | -1.59% | 1.07% | 8.5% |
| 2 | -0.85 | -0.10 | -1.21% | 0.81% | 6.5% |
| 5 | -0.73 | -0.08 | -1.08% | 0.70% | 5.6% |
| 10 | -0.55 | -0.03 | -0.86% | 0.56% | 4.4% |
| 20 | -0.50 | -0.04 | -0.82% | 0.51% | 4.0% |
| 40 | -0.44 | -0.04 | -0.79% | 0.47% | 3.7% |
| 60 | -0.46 | -0.09 | -0.88% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.10 | 0.10 | 0.10 | 0.12 | 0.13 | 0.15 | 0.16 | 0.15 | 0.17 | 0.17 | 0.14 | 0.13 | 0.15 | 0.15 | 0.17 | 0.16 | 0.16 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.05 | -0.57 | -0.54 | -1.41 | 0.12 | -0.34 |
| 2013 | 0.15 | -1.93 | -2.72 | -1.73 | -2.96 | -2.08 | -2.73 |
| 2014 | -0.02 | -0.30 | -1.06 | -0.85 | -2.01 | 0.12 | -0.44 |
| 2015 | 0.62 | -0.02 | -0.61 | 1.42 | 0.41 | 0.04 | -0.40 |
| 2016 | 0.01 | -1.73 | -2.36 | -2.17 | -3.22 | -0.55 | -1.04 |
| 2017 | 0.46 | 1.01 | 0.36 | 1.42 | 0.24 | 0.90 | 0.39 |
| 2018 | 0.04 | 0.47 | -0.17 | -0.32 | -1.47 | 0.29 | -0.23 |
| 2019 | -0.17 | 0.76 | 0.19 | -0.04 | -1.07 | -0.49 | -0.94 |
| 2020 | -0.01 | -0.40 | -0.71 | -0.17 | -0.77 | -0.60 | -0.83 |
| 2021 | 0.27 | 1.38 | 0.90 | 0.57 | -0.27 | 1.60 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.03

- Top 1% of name-days: 1884% of the gross P&L (13% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.11% against -0.05%).
- Against the market: long side 0.56% a year (Sharpe 0.42), short side -0.61% (Sharpe -0.49; positive = its names lagged the market); long share -1011%. Raw: long 8.43%, short -8.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | -0.00% | -0.00 | 0.29 |
| mid | 357% | -0.17% | -0.20 | 0.31 |
| high | -257% | 0.13% | 0.15 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | 0.068% | -138.8% | 1487 |
| SIG@2004-11-16 | SIG | -0.055% | 111.3% | 2505 |
| NRG@2004-03-25 | NRG | -0.044% | 90.1% | 2517 |
| MU@2004-01-02 | MU | 0.044% | -89.6% | 2259 |
| MSTR@2004-01-02 | MSTR | -0.042% | 86.5% | 2054 |
| EOG@2004-01-02 | EOG | 0.040% | -82.3% | 2517 |
| GCI@2004-01-02 | TGNA | 0.039% | -80.5% | 2517 |
| FSLR@2006-11-17 | FSLR | 0.039% | -78.9% | 2515 |
| STRP@2013-08-01 |  | -0.038% | 76.6% | 544 |
| MW@2004-01-02 | TLRD | -0.037% | 74.8% | 1948 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00159 | 151.2% | -0.2402% | 49.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00157 | 146.0% | 0.2288% | -46.7% |  |
| 2012-09-06 | MW@2004-01-02 | MW | -0.01142 | 18.7% | -0.2134% | 43.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00161 | 120.1% | -0.1937% | 39.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00103 | 168.1% | 0.1731% | -35.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1699% | -34.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00181 | 92.5% | 0.1671% | -34.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00171 | 95.9% | -0.1640% | 33.5% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | -0.00947 | 17.3% | -0.1634% | 33.4% |  |
| 2012-03-28 | PNR@2004-01-02 | PNR | -0.01063 | 15.1% | -0.1600% | 32.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: 321% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.24 (return a year -0.32% against -0.28%).
- Against the market: long side 0.56% a year (Sharpe 0.43), short side -0.84% (Sharpe -0.65; positive = its names lagged the market); long share -196%. Raw: long 8.43%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | -0.01% | -0.02 | 0.29 |
| mid | 46% | -0.13% | -0.15 | 0.31 |
| high | 49% | -0.14% | -0.16 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KMRT@2004-01-02 | SHLD | 0.089% | -32.4% | 1333 |
| FSLR@2006-11-17 | FSLR | 0.089% | -32.3% | 2270 |
| CHS@2004-01-02 | CHS | -0.064% | 23.1% | 1206 |
| ESPR@2013-06-26 | ESPR | -0.046% | 16.7% | 1412 |
| HAL@2004-01-02 | HAL | 0.040% | -14.4% | 2316 |
| SIG@2004-11-16 | SIG | -0.039% | 14.2% | 2267 |
| NRG@2004-03-25 | NRG | -0.039% | 14.2% | 2263 |
| RDUS@2014-06-06 | RDUS | 0.038% | -13.9% | 1511 |
| ALK@2004-01-02 | ALK | -0.038% | 13.8% | 2154 |
| EOG@2004-01-02 | EOG | 0.038% | -13.8% | 2288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-22 | CHS@2004-01-02 | CHS | -0.01790 | 16.6% | -0.2977% | 10.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2279% | -8.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00149 | 151.2% | -0.2253% | 8.2% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | 0.00847 | -21.7% | -0.1834% | 6.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00186 | 91.1% | -0.1698% | 6.2% |  |
| 2012-10-25 | PSSI@2004-01-02 | PSSI | -0.00519 | 32.3% | -0.1676% | 6.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00115 | 146.0% | 0.1672% | -6.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1655% | -6.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00144 | 114.4% | -0.1647% | 6.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00098 | 168.1% | 0.1641% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.03 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **56,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
