# r2_ow38_cost_basis_overhang__lt_ctrl

Control for OW38: z of the log total return t-756 .. t-253 (the 3-year return before the last year).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.40 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.62 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 16% / -5% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 4.55 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 4.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 1.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.27 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.46 | 0.14 |
| residual Sharpe after momentum and reversal | 0.40 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.35 |
| rank IC x 100 | 0.58 | 0.60 |
| IC t-stat | 4.55 | 3.68 |
| P&L t-stat, gross, unsmoothed | 1.34 | 0.42 |
| Sharpe, gross, best-net half-life | 0.53 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.12 |
| best-net half-life | 40 | 60 |
| style R² | 0.86 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.53 | **0.40** | 0.26 | 0.02 | 0.15 |
| unsmoothed (h0) | 0.46 | 0.30 | 0.26 | 0.04 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.08 | 0.13 | 0.09 | -0.03 | 0.04 | 0.37 | -0.02 | 0.89 | -0.07 | -0.34 | -0.38 | -0.28 | -0.36 | 0.35 | 0.86 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.46 | 0.29% | 0.88% | 7.0% |
| 2 | 0.24 | 0.48 | 0.75% | 0.48% | 3.8% |
| 5 | 0.29 | 0.49 | 0.89% | 0.38% | 3.1% |
| 10 | 0.32 | 0.51 | 0.99% | 0.34% | 2.7% |
| 20 | 0.35 | 0.53 | 1.08% | 0.32% | 2.5% |
| 40 | 0.35 | 0.53 | 1.09% | 0.30% | 2.4% |
| 60 | 0.34 | 0.52 | 1.04% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.58 | 0.59 | 0.59 | 0.58 | 0.59 | 0.58 | 0.58 | 0.58 | 0.58 | 0.59 | 0.58 | 0.59 | 0.58 | 0.59 | 0.59 | 0.60 | 0.59 | 0.60 | 0.60 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 0.99 | 0.73 | 0.95 | 0.39 | 1.00 | 0.76 |
| 2013 | 0.06 | -1.35 | -1.66 | -1.37 | -1.99 | -1.43 | -1.74 |
| 2014 | 0.20 | 0.68 | 0.43 | 0.27 | -0.24 | 0.74 | 0.50 |
| 2015 | 0.87 | 2.21 | 1.97 | 1.99 | 1.55 | 2.24 | 2.00 |
| 2016 | -0.24 | -1.39 | -1.54 | -1.32 | -1.58 | -1.41 | -1.56 |
| 2017 | 1.02 | 2.08 | 1.85 | 2.08 | 1.60 | 2.00 | 1.79 |
| 2018 | 0.63 | 0.74 | 0.49 | 0.43 | -0.05 | 0.79 | 0.55 |
| 2019 | 0.99 | 0.97 | 0.73 | 0.87 | 0.41 | 0.83 | 0.59 |
| 2020 | 1.41 | 2.51 | 2.37 | 2.63 | 2.37 | 2.45 | 2.31 |
| 2021 | 0.40 | -1.05 | -1.17 | -1.09 | -1.34 | -1.01 | -1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.53

- Top 1% of name-days: -62% of the gross P&L (16% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.89% against 1.65%).
- Against the market: long side 0.52% a year (Sharpe 0.23), short side 1.11% (Sharpe 0.57; positive = its names lagged the market); long share 32%. Raw: long 8.40%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.41% | 0.34 | 0.35 |
| mid | 60% | 0.99% | 0.69 | 0.34 |
| high | 15% | 0.25% | 0.16 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.090% | 5.5% | 862 |
| STRP@2013-08-01 |  | 0.087% | 5.3% | 397 |
| GME@2004-01-02 | GME | -0.076% | -4.6% | 2285 |
| PCYC@2004-01-02 |  | 0.071% | 4.3% | 857 |
| NVAX@2004-01-02 | NVAX | -0.068% | -4.1% | 985 |
| ITMN@2004-01-02 |  | -0.065% | -3.9% | 691 |
| WFR@2004-01-02 | SUNE | -0.062% | -3.8% | 671 |
| TREE@2008-08-21 | TREE | 0.061% | 3.7% | 1742 |
| AMHC@2004-01-02 | TVTY | -0.060% | -3.7% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.060% | -3.7% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00276 | 151.2% | 0.4174% | 2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00223 | 170.8% | -0.3808% | -2.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00424 | 68.6% | -0.2909% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00207 | 140.1% | 0.2906% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00200 | 145.0% | -0.2896% | -1.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00234 | 109.7% | -0.2571% | -1.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00256 | 97.6% | 0.2499% | 1.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00253 | 96.0% | 0.2429% | 1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00222 | -92.8% | 0.2056% | 1.2% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00151 | 134.8% | -0.2040% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -87% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.70% against 1.42%).
- Against the market: long side 0.39% a year (Sharpe 0.18), short side 1.00% (Sharpe 0.51; positive = its names lagged the market); long share 28%. Raw: long 8.27%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.39% | 0.32 | 0.36 |
| mid | 67% | 0.95% | 0.66 | 0.34 |
| high | 6% | 0.09% | 0.06 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.089% | 6.3% | 862 |
| GME@2004-01-02 | GME | -0.089% | -6.2% | 2285 |
| STRP@2013-08-01 |  | 0.086% | 6.0% | 397 |
| PCYC@2004-01-02 |  | 0.073% | 5.1% | 856 |
| ITMN@2004-01-02 |  | -0.062% | -4.4% | 690 |
| LL@2007-11-09 | LL | -0.062% | -4.4% | 2075 |
| AMHC@2004-01-02 | TVTY | -0.061% | -4.3% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.060% | 4.2% | 1394 |
| SDRL@2010-04-15 | SDRL | 0.059% | 4.2% | 828 |
| WFR@2004-01-02 | SUNE | -0.057% | -4.0% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00251 | 170.8% | -0.4279% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00267 | 151.2% | 0.4031% | 2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00203 | 140.1% | 0.2851% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00189 | 145.0% | -0.2745% | -1.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00377 | 68.6% | -0.2588% | -1.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00252 | 96.0% | 0.2420% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00174 | 134.8% | -0.2351% | -1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00231 | 97.6% | 0.2253% | 1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00202 | 109.7% | -0.2217% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00209 | 103.9% | -0.2175% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.58 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **36,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
