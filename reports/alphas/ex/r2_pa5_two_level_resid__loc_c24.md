# r2_pa5_two_level_resid__loc_c24

The local leg alone with clusters of about 24 names (broader themes).

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.74 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.21 / -0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 18% / 24% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.96 |
| IC t-stat (Newey-West, 10 lags) | -3.18 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -3.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.06 |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -2.57 |
| annual return, net of 5 bps | -1.77% |
| daily turnover | 9.3% |
| cost-model cost a year | 3.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.74 | -0.86 |
| residual Sharpe after momentum and reversal | -0.19 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | -0.21 | -0.30 |
| rank IC x 100 | -0.22 | -0.27 |
| IC t-stat | -3.18 | -3.41 |
| P&L t-stat, gross, unsmoothed | -2.06 | -2.21 |
| Sharpe, gross, best-net half-life | -0.21 | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 | -1.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.21 | **-0.19** | 0.10 | -0.07 | 0.10 |
| unsmoothed (h0) | -0.74 | -0.38 | -0.03 | -0.21 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.15 | 0.01 | 0.07 | -0.07 | -0.09 | 0.24 | 0.16 | 0.09 | 0.14 | -0.11 | -0.13 | -0.05 | -0.08 | 0.12 | 0.12 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.53 | -0.74 | -9.14% | 7.67% | 60.8% |
| 2 | -3.30 | -0.50 | -5.36% | 4.30% | 34.1% |
| 5 | -2.45 | -0.41 | -4.01% | 3.08% | 24.5% |
| 10 | -2.10 | -0.51 | -3.40% | 2.33% | 18.5% |
| 20 | -1.87 | -0.62 | -3.02% | 1.76% | 14.0% |
| 40 | -1.25 | -0.26 | -2.03% | 1.36% | 10.8% |
| 60 | -1.06 | -0.21 | -1.77% | 1.18% | 9.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.26 | -0.20 | -0.10 | -0.05 | 0.01 | -0.01 | -0.00 | -0.00 | 0.02 | 0.05 | 0.05 | 0.09 | 0.09 | 0.00 | -0.06 | -0.10 | -0.16 | -0.22 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.96 | -0.11 | -0.06 | -7.03 | 0.96 | -0.11 |
| 2013 | -0.19 | -0.01 | -1.21 | -1.08 | -8.72 | -0.01 | -1.21 |
| 2014 | 0.00 | -0.88 | -1.76 | 0.94 | -5.57 | -0.88 | -1.76 |
| 2015 | -0.30 | 0.01 | -0.90 | -0.27 | -6.16 | 0.01 | -0.90 |
| 2016 | -0.38 | 0.54 | -0.41 | -1.65 | -6.84 | 0.54 | -0.41 |
| 2017 | -0.31 | -1.18 | -2.09 | -0.52 | -6.57 | -1.18 | -2.09 |
| 2018 | -0.22 | -0.78 | -1.66 | -0.99 | -6.93 | -0.78 | -1.66 |
| 2019 | -0.21 | 0.89 | -0.01 | -0.68 | -6.75 | 0.89 | -0.01 |
| 2020 | -0.51 | -0.20 | -0.81 | -2.01 | -4.55 | -0.20 | -0.81 |
| 2021 | -0.14 | -1.09 | -1.85 | 0.09 | -4.24 | -1.09 | -1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.21

- Top 1% of name-days: -40% of the gross P&L (18% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.33% against -0.35%).
- Against the market: long side -0.34% a year (Sharpe -0.29), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 98%. Raw: long 7.53%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -63% | 0.22% | 0.21 | 0.36 |
| mid | -9% | 0.03% | 0.03 | 0.33 |
| high | 172% | -0.60% | -0.69 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.079% | -22.8% | 1183 |
| OMER@2009-10-08 | OMER | -0.055% | 15.9% | 1353 |
| PBYI@2012-10-19 | PBYI | -0.049% | 14.2% | 1743 |
| TGTX@2013-05-30 | TGTX | -0.048% | 14.0% | 1112 |
| ITCI@2014-01-31 | ITCI | -0.047% | 13.7% | 1297 |
| WATT@2014-03-28 | WATT | -0.047% | 13.5% | 531 |
| CRAY@2004-01-02 |  | 0.045% | -12.9% | 1301 |
| EBIX@2004-01-02 | EBIX | 0.042% | -12.3% | 2193 |
| ZGNX@2010-11-23 | ZGNX | -0.042% | 12.2% | 1055 |
| OCZ@2010-04-23 | OCZ | 0.041% | -11.9% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00305 | 295.4% | -0.9002% | 26.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00280 | 172.2% | -0.4821% | 14.0% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | -0.00711 | -39.9% | 0.2837% | -8.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00344 | 78.6% | 0.2702% | -7.8% |  |
| 2021-09-28 | GOGO@2013-06-21 | GOGO | -0.00635 | 37.6% | -0.2390% | 6.9% |  |
| 2021-11-09 | AMRS@2010-09-28 | AMRS | -0.00611 | -38.7% | 0.2362% | -6.8% |  |
| 2018-06-29 | XLRN@2013-09-19 | XLRN | 0.00531 | 42.8% | 0.2270% | -6.6% |  |
| 2017-05-25 | AERI@2013-10-25 | AERI | -0.00617 | 34.0% | -0.2096% | 6.1% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00299 | -69.4% | 0.2073% | -6.0% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | -0.00533 | 38.2% | -0.2034% | 5.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.74

- Top 1% of name-days: 16% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.77 (return a year -1.23% against -1.22%).
- Against the market: long side -0.53% a year (Sharpe -0.50), short side -0.69% (Sharpe -0.67; positive = its names lagged the market); long share 43%. Raw: long 7.36%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | -0.06% | -0.08 | 0.31 |
| mid | 39% | -0.47% | -0.54 | 0.33 |
| high | 56% | -0.69% | -0.75 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXPE@2005-08-09 | EXPE | -0.044% | 3.6% | 2116 |
| AIR@2004-01-02 | AIR | -0.035% | 2.9% | 1668 |
| WTW@2004-01-02 | WW | 0.035% | -2.8% | 1185 |
| NVTA@2015-02-12 | NVTA | -0.033% | 2.7% | 709 |
| SZI@2004-05-12 | XPO | 0.033% | -2.7% | 1666 |
| HQY@2014-07-31 | HQY | 0.033% | -2.7% | 1023 |
| Z@2011-07-20 | Z | -0.033% | 2.7% | 1661 |
| UNT@2004-01-02 | UNT | -0.032% | 2.6% | 1396 |
| TLRY@2018-07-19 | TLRY | 0.032% | -2.6% | 440 |
| NKTR@2004-01-02 | NKTR | -0.030% | 2.5% | 1416 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00149 | 170.8% | 0.2551% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00147 | 168.1% | 0.2473% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00173 | 130.0% | 0.2248% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2091% | -1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00129 | 120.1% | -0.1553% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00119 | 130.4% | -0.1548% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1448% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00129 | 112.2% | -0.1448% | 1.2% |  |
| 2018-12-24 | MB@2015-06-19 | MB | -0.00208 | 65.0% | -0.1349% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00146 | 89.7% | 0.1311% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.13 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **11,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
