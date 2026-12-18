# r2_ow38_cost_basis_overhang__rank

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; rank transform.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.85** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.94 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 13% / 20% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 3.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.97% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.18 |
| residual Sharpe after momentum and reversal | 0.94 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.49 |
| rank IC x 100 | 0.44 | 0.67 |
| IC t-stat | 3.17 | 3.60 |
| P&L t-stat, gross, unsmoothed | -0.49 | -0.56 |
| Sharpe, gross, best-net half-life | 0.85 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.85 | **0.94** | 0.37 | -0.07 | 0.46 |
| unsmoothed (h0) | -0.18 | 0.08 | 0.25 | -0.37 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.23 | 0.01 | 0.10 | -0.03 | -0.23 | 0.61 | 0.08 | 0.60 | 0.23 | -0.42 | -0.40 | -0.23 | -0.31 | 0.27 | 0.74 | 0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.18 | -2.39% | 1.65% | 13.1% |
| 2 | -0.40 | -0.01 | -1.06% | 0.78% | 6.2% |
| 5 | -0.15 | 0.17 | -0.39% | 0.56% | 4.5% |
| 10 | 0.10 | 0.37 | 0.24% | 0.45% | 3.5% |
| 20 | 0.34 | 0.59 | 0.88% | 0.37% | 2.9% |
| 40 | 0.54 | 0.77 | 1.36% | 0.32% | 2.6% |
| 60 | 0.63 | 0.85 | 1.55% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.48 | 0.50 | 0.53 | 0.54 | 0.56 | 0.58 | 0.57 | 0.59 | 0.60 | 0.60 | 0.63 | 0.65 | 0.69 | 0.69 | 0.70 | 0.70 | 0.71 | 0.75 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.09 | -0.41 | -2.41 | -3.77 | -0.09 | -0.41 |
| 2013 | 0.38 | 0.58 | 0.24 | 0.70 | -0.45 | 0.58 | 0.24 |
| 2014 | 0.10 | 1.12 | 0.84 | 0.47 | -0.47 | 1.12 | 0.84 |
| 2015 | 0.62 | 2.66 | 2.36 | 1.08 | 0.02 | 2.66 | 2.36 |
| 2016 | -0.28 | -0.95 | -1.24 | -1.15 | -2.05 | -0.95 | -1.24 |
| 2017 | 0.49 | 1.92 | 1.68 | 0.95 | -0.02 | 1.92 | 1.68 |
| 2018 | 0.74 | 1.45 | 1.21 | 0.51 | -0.41 | 1.45 | 1.21 |
| 2019 | 0.60 | 0.31 | 0.04 | -0.41 | -1.41 | 0.31 | 0.04 |
| 2020 | 0.86 | 0.90 | 0.74 | -0.59 | -0.96 | 0.90 | 0.74 |
| 2021 | 1.19 | 0.91 | 0.76 | -0.39 | -0.85 | 0.91 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.85

- Top 1% of name-days: -35% of the gross P&L (13% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.15% against 2.11%).
- Against the market: long side 1.13% a year (Sharpe 0.87), short side 0.97% (Sharpe 0.69; positive = its names lagged the market); long share 54%. Raw: long 9.00%, short -6.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.53% | 0.55 | 0.34 |
| mid | 59% | 1.25% | 1.10 | 0.34 |
| high | 16% | 0.33% | 0.26 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.061% | 2.9% | 2014 |
| STRP@2013-08-01 |  | 0.053% | 2.5% | 565 |
| STMP@2004-01-02 |  | 0.042% | 2.0% | 2475 |
| NFLX@2004-01-02 | NFLX | 0.038% | 1.8% | 2517 |
| CPE@2004-01-02 | CPE | 0.038% | 1.8% | 1426 |
| CLVS@2011-11-16 | CLVS | 0.038% | 1.8% | 1913 |
| MKTX@2004-11-05 | MKTX | 0.037% | 1.8% | 2517 |
| SM@2004-01-02 | SM | 0.035% | 1.7% | 2307 |
| UBNT@2011-10-14 | UI | 0.035% | 1.7% | 2307 |
| CWEI@2004-01-02 |  | 0.034% | 1.6% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00177 | 281.1% | 0.4981% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00227 | 199.7% | 0.4527% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00151 | 151.2% | 0.2282% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00116 | 170.8% | -0.1979% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00067 | 295.4% | -0.1968% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1862% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00142 | 112.2% | 0.1596% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00138 | 108.0% | 0.1490% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1445% | -0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00140 | 99.8% | 0.1401% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 292% of the gross P&L (13% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.48% against -0.49%).
- Against the market: long side -0.29% a year (Sharpe -0.19), short side -0.21% (Sharpe -0.14; positive = its names lagged the market); long share 58%. Raw: long 7.59%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | -0.19% | -0.17 | 0.35 |
| mid | -38% | 0.19% | 0.16 | 0.34 |
| high | 100% | -0.49% | -0.35 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.073% | -15.0% | 2012 |
| STRP@2013-08-01 |  | 0.048% | -9.8% | 565 |
| SAGE@2014-07-18 | SAGE | 0.045% | -9.1% | 1623 |
| BOOT@2014-10-30 | BOOT | 0.042% | -8.5% | 1471 |
| MGNX@2013-10-10 | MGNX | -0.039% | 8.0% | 1742 |
| LL@2007-11-09 | LL | -0.039% | 7.8% | 2075 |
| CWEI@2004-01-02 |  | 0.036% | -7.4% | 1340 |
| AMC@2013-12-18 | AMC | 0.034% | -7.0% | 1491 |
| FOSL@2004-01-02 | FOSL | 0.033% | -6.8% | 2053 |
| TASR@2004-01-02 | AXON | 0.032% | -6.6% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00139 | 281.1% | 0.3910% | -8.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00161 | 199.7% | 0.3210% | -6.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00192 | 151.2% | 0.2896% | -5.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00142 | 146.0% | 0.2073% | -4.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00096 | 170.8% | -0.1646% | 3.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00206 | 78.6% | 0.1622% | -3.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00132 | 112.2% | 0.1475% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1374% | 2.8% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | 0.00216 | -57.2% | -0.1234% | 2.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00167 | 70.0% | 0.1171% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.42 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **34,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
