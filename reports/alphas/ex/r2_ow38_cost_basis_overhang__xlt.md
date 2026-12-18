# r2_ow38_cost_basis_overhang__xlt

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; resid on every price path: as __xpx plus the return t-756 .. t-253 and the 756-session mean-price ratio.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.12 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.27 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.32 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 17% / 12% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.27 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.93 |
| Sharpe, net, traded one session later | 0.94 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 1.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 0.94 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 1.12 | 0.91 |
| residual Sharpe after momentum and reversal | 1.27 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 0.99 |
| rank IC x 100 | 0.15 | 0.36 |
| IC t-stat | 2.09 | 3.90 |
| P&L t-stat, gross, unsmoothed | 3.27 | 2.57 |
| Sharpe, gross, best-net half-life | 1.28 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.93 | 0.69 |
| best-net half-life | 20 | 20 |
| style R² | 0.17 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.28 | **1.27** | 0.06 | -0.02 | 0.03 |
| unsmoothed (h0) | 1.12 | 0.96 | 0.06 | 0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | -0.14 | 0.09 | -0.04 | -0.26 | 0.13 | 0.03 | 0.03 | 0.17 | -0.22 | -0.12 | 0.00 | -0.03 | -0.02 | 0.17 | 1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 1.12 | 0.55% | 1.22% | 9.7% |
| 2 | 0.68 | 1.18 | 1.19% | 0.61% | 4.8% |
| 5 | 0.80 | 1.21 | 1.37% | 0.46% | 3.6% |
| 10 | 0.88 | 1.25 | 1.49% | 0.39% | 3.1% |
| 20 | 0.93 | 1.28 | 1.55% | 0.34% | 2.7% |
| 40 | 0.93 | 1.27 | 1.51% | 0.31% | 2.5% |
| 60 | 0.91 | 1.25 | 1.46% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.17 | 0.18 | 0.17 | 0.19 | 0.19 | 0.19 | 0.19 | 0.20 | 0.20 | 0.21 | 0.18 | 0.19 | 0.20 | 0.20 | 0.22 | 0.22 | 0.22 | 0.22 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.26 | -0.14 | 0.16 | -0.73 | 0.26 | -0.14 |
| 2013 | 0.08 | 0.88 | 0.46 | 0.44 | -0.60 | 0.88 | 0.46 |
| 2014 | 0.46 | 3.06 | 2.64 | 3.12 | 2.02 | 3.06 | 2.64 |
| 2015 | 0.03 | 0.63 | 0.21 | -0.09 | -1.09 | 0.63 | 0.21 |
| 2016 | -0.07 | 2.42 | 2.07 | 2.57 | 1.70 | 2.42 | 2.07 |
| 2017 | -0.31 | 0.42 | 0.04 | -0.40 | -1.32 | 0.42 | 0.04 |
| 2018 | 0.06 | 0.53 | 0.14 | 0.20 | -0.71 | 0.53 | 0.14 |
| 2019 | 0.24 | 0.93 | 0.58 | 1.07 | 0.14 | 0.93 | 0.58 |
| 2020 | 0.48 | 1.40 | 1.08 | 2.34 | 1.71 | 1.40 | 1.08 |
| 2021 | 0.47 | 2.05 | 1.78 | 1.16 | 0.62 | 2.05 | 1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.28

- Top 1% of name-days: 31% of the gross P&L (17% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 2.10% against 2.14%).
- Against the market: long side 1.05% a year (Sharpe 0.74), short side 1.10% (Sharpe 0.60; positive = its names lagged the market); long share 49%. Raw: long 8.91%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.76% | 0.69 | 0.36 |
| mid | 37% | 0.80% | 0.78 | 0.33 |
| high | 27% | 0.58% | 0.58 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.077% | 3.6% | 1948 |
| GME@2004-01-02 | GME | 0.076% | 3.5% | 2285 |
| ENPH@2012-03-30 | ENPH | -0.067% | -3.1% | 862 |
| SM@2004-01-02 | SM | 0.066% | 3.1% | 2307 |
| CWEI@2004-01-02 |  | 0.062% | 2.9% | 1340 |
| BLUE@2013-06-19 | BLUE | -0.058% | -2.7% | 1394 |
| SVU@2004-01-02 |  | 0.056% | 2.6% | 1220 |
| OLG@2004-01-02 | BRS | 0.054% | 2.5% | 1742 |
| SDRL@2010-04-15 | SDRL | -0.054% | -2.5% | 828 |
| KERX@2004-01-02 | KERX | 0.053% | 2.5% | 991 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00280 | 199.7% | 0.5587% | 2.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00271 | 108.0% | 0.2930% | 1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00163 | 168.1% | -0.2741% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00132 | 193.5% | -0.2549% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00207 | 112.2% | 0.2320% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00158 | 146.0% | 0.2311% | 1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00229 | 96.0% | -0.2199% | -1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00233 | 87.7% | 0.2040% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00149 | 130.0% | 0.1942% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1871% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.12

- Top 1% of name-days: 33% of the gross P&L (17% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 1.93% against 2.01%).
- Against the market: long side 1.29% a year (Sharpe 0.74), short side 0.73% (Sharpe 0.36; positive = its names lagged the market); long share 64%. Raw: long 9.17%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.79% | 0.68 | 0.36 |
| mid | 38% | 0.76% | 0.67 | 0.33 |
| high | 23% | 0.47% | 0.43 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SIG@2004-11-16 | SIG | 0.091% | 4.5% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.068% | -3.4% | 862 |
| ENDP@2004-01-02 | ENDP | 0.067% | 3.3% | 1948 |
| SVU@2004-01-02 |  | 0.065% | 3.2% | 1213 |
| WATT@2014-03-28 | WATT | -0.059% | -2.9% | 547 |
| WLT@2004-01-02 | WLT | -0.057% | -2.8% | 670 |
| SM@2004-01-02 | SM | 0.054% | 2.7% | 2307 |
| SAGE@2014-07-18 | SAGE | 0.053% | 2.7% | 1118 |
| PLCE@2004-01-02 | PLCE | 0.053% | 2.6% | 2517 |
| BLUE@2013-06-19 | BLUE | -0.053% | -2.6% | 1394 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00265 | 199.7% | 0.5293% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00189 | 168.1% | -0.3182% | -1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00212 | 146.0% | 0.3100% | 1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00213 | 130.0% | 0.2770% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00237 | 108.0% | 0.2561% | 1.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00262 | 96.0% | -0.2514% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00217 | 112.2% | 0.2432% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00162 | 145.0% | -0.2348% | -1.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00269 | 73.9% | 0.1988% | 1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00224 | 87.7% | 0.1964% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.05 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **35,954**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
