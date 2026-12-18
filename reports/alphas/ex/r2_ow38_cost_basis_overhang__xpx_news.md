# r2_ow38_cost_basis_overhang__xpx_news

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx where its sign matches news.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.72 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -104% / 16% / 22% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0057 / 2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 1.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | -0.05 |
| residual Sharpe after momentum and reversal | 0.72 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.42 |
| rank IC x 100 | 0.11 | 0.22 |
| IC t-stat | 1.16 | 1.71 |
| P&L t-stat, gross, unsmoothed | 0.19 | -0.15 |
| Sharpe, gross, best-net half-life | 0.69 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.72** | 0.42 | -0.08 | 0.47 |
| unsmoothed (h0) | 0.07 | 0.39 | 0.22 | -0.37 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.23 | 0.03 | 0.10 | -0.03 | -0.18 | 0.62 | 0.09 | 0.61 | 0.22 | -0.41 | -0.42 | -0.23 | -0.33 | 0.27 | 0.74 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 0.07 | -3.80% | 3.75% | 29.8% |
| 2 | -0.61 | 0.05 | -1.80% | 1.69% | 13.4% |
| 5 | -0.35 | 0.11 | -1.02% | 1.10% | 8.7% |
| 10 | -0.09 | 0.26 | -0.25% | 0.78% | 6.2% |
| 20 | 0.19 | 0.46 | 0.55% | 0.55% | 4.3% |
| 40 | 0.38 | 0.61 | 1.07% | 0.41% | 3.3% |
| 60 | 0.47 | 0.69 | 1.32% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.09 | 0.11 | 0.12 | 0.11 | 0.14 | 0.13 | 0.11 | 0.13 | 0.10 | 0.17 | 0.18 | 0.19 | 0.21 | 0.22 | 0.27 | 0.23 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.13 | -0.41 | -1.35 | -3.35 | -0.13 | -0.41 |
| 2013 | -0.11 | 0.36 | 0.02 | 0.44 | -1.80 | 0.36 | 0.02 |
| 2014 | 0.10 | 1.42 | 1.16 | 1.62 | 0.06 | 1.42 | 1.16 |
| 2015 | 0.07 | 1.80 | 1.56 | 0.51 | -0.82 | 1.80 | 1.56 |
| 2016 | -0.29 | -0.82 | -1.06 | -1.29 | -2.80 | -0.82 | -1.06 |
| 2017 | 0.08 | 1.40 | 1.16 | 1.30 | -0.50 | 1.40 | 1.16 |
| 2018 | 0.47 | 0.71 | 0.46 | 0.39 | -1.40 | 0.71 | 0.46 |
| 2019 | 0.18 | 0.38 | 0.13 | -0.55 | -1.93 | 0.38 | 0.13 |
| 2020 | 0.42 | 1.08 | 0.92 | 0.35 | -0.54 | 1.08 | 0.92 |
| 2021 | 0.29 | 0.63 | 0.45 | -0.57 | -1.65 | 0.63 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: -104% of the gross P&L (16% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.90% against 1.94%).
- Against the market: long side 0.81% a year (Sharpe 0.57), short side 1.13% (Sharpe 0.49; positive = its names lagged the market); long share 42%. Raw: long 8.67%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.28% | 0.24 | 0.35 |
| mid | 63% | 1.22% | 0.90 | 0.33 |
| high | 22% | 0.43% | 0.29 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.095% | 4.9% | 2285 |
| ICPT@2012-10-11 | ICPT | 0.078% | 4.0% | 2014 |
| CPE@2004-01-02 | CPE | 0.068% | 3.5% | 1426 |
| CWEI@2004-01-02 |  | 0.067% | 3.5% | 1340 |
| SM@2004-01-02 | SM | 0.058% | 3.0% | 2307 |
| AMC@2013-12-18 | AMC | 0.056% | 2.9% | 1491 |
| CLVS@2011-11-16 | CLVS | 0.054% | 2.8% | 1913 |
| ITCI@2014-01-31 | ITCI | -0.049% | -2.5% | 1595 |
| ITMN@2004-01-02 |  | -0.047% | -2.4% | 691 |
| AVII@2004-01-02 | SRPT | 0.044% | 2.3% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00432 | 199.7% | 0.8623% | 4.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00249 | 281.1% | 0.7011% | 3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00191 | 170.8% | -0.3267% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00142 | 193.5% | -0.2750% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2234% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00139 | 151.2% | 0.2107% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00153 | 134.8% | 0.2062% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00205 | 95.2% | 0.1954% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00180 | 108.0% | 0.1944% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00133 | 145.0% | -0.1922% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -1272% of the gross P&L (19% of the absolute contributions); top 10 names: 197%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.03% against 0.20%).
- Against the market: long side 0.04% a year (Sharpe 0.03), short side 0.16% (Sharpe 0.06; positive = its names lagged the market); long share 21%. Raw: long 7.93%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 220% | 0.45% | 0.35 | 0.35 |
| mid | 49% | 0.10% | 0.07 | 0.33 |
| high | -170% | -0.35% | -0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.074% | 36.5% | 2307 |
| AMC@2013-12-18 | AMC | 0.073% | 35.7% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.071% | 34.7% | 1951 |
| ICPT@2012-10-11 | ICPT | 0.070% | 34.4% | 2011 |
| ESPR@2013-06-26 | ESPR | 0.068% | 33.3% | 1762 |
| LL@2007-11-09 | LL | -0.061% | -30.1% | 2075 |
| STRP@2013-08-01 |  | 0.059% | 29.2% | 565 |
| MAXR@2017-10-10 | MAXR | -0.052% | -25.5% | 748 |
| BOOT@2014-10-30 | BOOT | 0.051% | 25.3% | 1471 |
| MNK@2013-07-01 | MNK | 0.048% | 23.6% | 1301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00242 | 295.4% | 0.7136% | 35.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00298 | 199.7% | 0.5961% | 29.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00168 | 281.1% | 0.4730% | 23.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00261 | 170.8% | -0.4456% | -21.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00273 | 151.2% | 0.4128% | 20.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00276 | 145.0% | -0.3995% | -19.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00254 | 130.4% | -0.3309% | -16.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00267 | 112.2% | 0.2990% | 14.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00267 | 108.0% | 0.2879% | 14.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00290 | -89.9% | -0.2610% | -12.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.09 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **35,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
