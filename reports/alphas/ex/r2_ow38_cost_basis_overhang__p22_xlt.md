# r2_ow38_cost_basis_overhang__p22_xlt

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; CGO at t-22, resid as __xlt.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.31 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.39 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 17% / 13% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.97 |
| Sharpe, net, traded one session later | 0.97 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 1.62% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 1.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 0.97 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 1.18 | 0.89 |
| residual Sharpe after momentum and reversal | 1.31 | 1.15 |
| Sharpe, gross, returns clipped at ±30% | 1.39 | 1.05 |
| rank IC x 100 | 0.14 | 0.33 |
| IC t-stat | 1.98 | 3.50 |
| P&L t-stat, gross, unsmoothed | 3.29 | 2.48 |
| Sharpe, gross, best-net half-life | 1.32 | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.97 | 0.73 |
| best-net half-life | 20 | 20 |
| style R² | 0.16 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.32 | **1.31** | 0.06 | -0.02 | 0.02 |
| unsmoothed (h0) | 1.18 | 1.02 | 0.05 | 0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.13 | 0.08 | -0.05 | -0.25 | 0.11 | 0.03 | 0.01 | 0.20 | -0.20 | -0.09 | 0.01 | -0.02 | -0.01 | 0.16 | 1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 1.18 | 0.60% | 1.30% | 10.3% |
| 2 | 0.68 | 1.19 | 1.20% | 0.64% | 5.1% |
| 5 | 0.80 | 1.23 | 1.38% | 0.48% | 3.8% |
| 10 | 0.90 | 1.29 | 1.53% | 0.40% | 3.2% |
| 20 | 0.97 | 1.32 | 1.62% | 0.35% | 2.8% |
| 40 | 0.95 | 1.30 | 1.57% | 0.32% | 2.5% |
| 60 | 0.93 | 1.27 | 1.51% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.16 | 0.17 | 0.17 | 0.18 | 0.18 | 0.19 | 0.18 | 0.19 | 0.19 | 0.21 | 0.20 | 0.21 | 0.21 | 0.22 | 0.23 | 0.22 | 0.24 | 0.25 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.09 | -0.30 | 0.20 | -0.73 | 0.09 | -0.30 |
| 2013 | 0.13 | 0.81 | 0.38 | 1.25 | 0.18 | 0.81 | 0.38 |
| 2014 | 0.43 | 2.56 | 2.12 | 2.73 | 1.59 | 2.56 | 2.12 |
| 2015 | 0.04 | 0.88 | 0.47 | -0.04 | -1.08 | 0.88 | 0.47 |
| 2016 | -0.13 | 2.43 | 2.08 | 2.35 | 1.41 | 2.43 | 2.08 |
| 2017 | -0.29 | 0.63 | 0.25 | -0.00 | -0.92 | 0.63 | 0.25 |
| 2018 | 0.14 | 0.70 | 0.32 | 0.66 | -0.27 | 0.70 | 0.32 |
| 2019 | 0.23 | 0.82 | 0.47 | 0.75 | -0.17 | 0.82 | 0.47 |
| 2020 | 0.39 | 1.61 | 1.28 | 2.14 | 1.45 | 1.61 | 1.28 |
| 2021 | 0.44 | 2.31 | 2.05 | 1.44 | 0.84 | 2.31 | 2.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.32

- Top 1% of name-days: 35% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.39 (return a year 2.22% against 2.22%).
- Against the market: long side 1.14% a year (Sharpe 0.81), short side 1.08% (Sharpe 0.61; positive = its names lagged the market); long share 51%. Raw: long 9.00%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.82% | 0.72 | 0.36 |
| mid | 36% | 0.79% | 0.78 | 0.33 |
| high | 27% | 0.60% | 0.58 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.086% | 3.9% | 2285 |
| ENDP@2004-01-02 | ENDP | 0.079% | 3.6% | 1948 |
| SM@2004-01-02 | SM | 0.072% | 3.3% | 2307 |
| CWEI@2004-01-02 |  | 0.069% | 3.1% | 1340 |
| ENPH@2012-03-30 | ENPH | -0.063% | -2.8% | 862 |
| SDRL@2010-04-15 | SDRL | -0.059% | -2.6% | 828 |
| BLUE@2013-06-19 | BLUE | -0.059% | -2.6% | 1394 |
| OLG@2004-01-02 | BRS | 0.055% | 2.5% | 1742 |
| SVU@2004-01-02 |  | 0.054% | 2.4% | 1220 |
| KERX@2004-01-02 | KERX | 0.053% | 2.4% | 991 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00275 | 199.7% | 0.5495% | 2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00186 | 193.5% | -0.3596% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00274 | 108.0% | 0.2958% | 1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00209 | 140.1% | -0.2923% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00194 | 112.2% | 0.2172% | 1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00127 | 168.1% | -0.2137% | -1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00229 | 87.7% | 0.2009% | 0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00208 | 96.0% | -0.1992% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1953% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00150 | 130.0% | 0.1952% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 39% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 2.12% against 2.15%).
- Against the market: long side 1.37% a year (Sharpe 0.84), short side 0.79% (Sharpe 0.41; positive = its names lagged the market); long share 64%. Raw: long 9.25%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.89% | 0.71 | 0.36 |
| mid | 39% | 0.84% | 0.77 | 0.33 |
| high | 19% | 0.41% | 0.37 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.074% | 3.5% | 2307 |
| SIG@2004-11-16 | SIG | 0.074% | 3.5% | 2517 |
| APPY@2007-08-28 | RIOT | 0.067% | 3.1% | 439 |
| GME@2004-01-02 | GME | 0.064% | 3.0% | 2285 |
| SVU@2004-01-02 |  | 0.062% | 2.9% | 1213 |
| ITCI@2014-01-31 | ITCI | -0.060% | -2.8% | 1238 |
| SAGE@2014-07-18 | SAGE | 0.058% | 2.7% | 1118 |
| ENDP@2004-01-02 | ENDP | 0.058% | 2.7% | 1948 |
| SDRL@2010-04-15 | SDRL | -0.056% | -2.6% | 828 |
| ENPH@2012-03-30 | ENPH | -0.056% | -2.6% | 862 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00263 | 199.7% | 0.5258% | 2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00267 | 146.0% | 0.3897% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00149 | 230.9% | -0.3450% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00229 | 130.0% | 0.2973% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00204 | 145.0% | -0.2959% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00149 | 193.5% | -0.2882% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00162 | 168.1% | -0.2727% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00190 | 140.1% | -0.2659% | -1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00269 | 96.0% | -0.2581% | -1.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00238 | 108.0% | 0.2576% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.05 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **35,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
