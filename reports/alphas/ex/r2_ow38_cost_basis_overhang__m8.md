# r2_ow38_cost_basis_overhang__m8

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; cost window 8 quarters.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.67 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 16% / 6% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.60 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.49% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 1.18% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.19 |
| residual Sharpe after momentum and reversal | 0.67 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.39 |
| rank IC x 100 | 0.32 | 0.57 |
| IC t-stat | 2.51 | 3.23 |
| P&L t-stat, gross, unsmoothed | -0.60 | -0.56 |
| Sharpe, gross, best-net half-life | 0.68 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.67** | 0.47 | -0.07 | 0.48 |
| unsmoothed (h0) | -0.22 | 0.01 | 0.32 | -0.46 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.26 | -0.04 | 0.09 | -0.00 | -0.25 | 0.62 | 0.05 | 0.57 | 0.27 | -0.41 | -0.37 | -0.20 | -0.28 | 0.26 | 0.74 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.22 | -2.84% | 1.83% | 14.5% |
| 2 | -0.41 | -0.07 | -1.34% | 0.87% | 6.9% |
| 5 | -0.19 | 0.09 | -0.60% | 0.63% | 5.0% |
| 10 | 0.02 | 0.26 | 0.07% | 0.50% | 4.0% |
| 20 | 0.23 | 0.44 | 0.73% | 0.41% | 3.3% |
| 40 | 0.39 | 0.59 | 1.23% | 0.37% | 2.9% |
| 60 | 0.48 | 0.68 | 1.49% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.36 | 0.37 | 0.40 | 0.41 | 0.42 | 0.45 | 0.45 | 0.47 | 0.49 | 0.47 | 0.50 | 0.53 | 0.57 | 0.57 | 0.58 | 0.59 | 0.60 | 0.62 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | -0.51 | -0.78 | -2.84 | -4.00 | -0.51 | -0.78 |
| 2013 | 0.38 | 1.06 | 0.78 | 1.22 | 0.29 | 1.06 | 0.78 |
| 2014 | -0.03 | 1.56 | 1.33 | 0.89 | 0.18 | 1.56 | 1.33 |
| 2015 | 0.34 | 2.12 | 1.90 | 0.69 | -0.09 | 2.12 | 1.90 |
| 2016 | -0.14 | -0.96 | -1.16 | -0.62 | -1.31 | -0.96 | -1.16 |
| 2017 | 0.38 | 1.59 | 1.38 | 0.44 | -0.41 | 1.59 | 1.38 |
| 2018 | 0.60 | 1.01 | 0.78 | 0.28 | -0.57 | 1.01 | 0.78 |
| 2019 | 0.53 | 0.12 | -0.11 | -0.31 | -1.11 | 0.12 | -0.11 |
| 2020 | 0.72 | 0.52 | 0.37 | -0.80 | -1.15 | 0.52 | 0.37 |
| 2021 | 0.85 | 0.77 | 0.63 | -0.60 | -1.04 | 0.77 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: -95% of the gross P&L (16% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.16% against 2.09%).
- Against the market: long side 0.91% a year (Sharpe 0.55), short side 1.18% (Sharpe 0.49; positive = its names lagged the market); long share 43%. Raw: long 8.77%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.40% | 0.30 | 0.37 |
| mid | 67% | 1.41% | 0.99 | 0.34 |
| high | 14% | 0.29% | 0.21 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.079% | 3.8% | 2014 |
| GME@2004-01-02 | GME | 0.061% | 2.9% | 2285 |
| ATRA@2014-10-16 | ATRA | -0.055% | -2.6% | 1562 |
| STMP@2004-01-02 |  | 0.053% | 2.5% | 2475 |
| AXSM@2015-11-19 | AXSM | -0.053% | -2.5% | 695 |
| ITMN@2004-01-02 |  | -0.049% | -2.4% | 691 |
| CPE@2004-01-02 | CPE | 0.049% | 2.3% | 1426 |
| CLVS@2011-11-16 | CLVS | 0.047% | 2.3% | 1913 |
| TGTX@2013-05-30 | TGTX | -0.047% | -2.2% | 1579 |
| STRP@2013-08-01 |  | 0.046% | 2.2% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00233 | 281.1% | 0.6551% | 3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00261 | 199.7% | 0.5212% | 2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00212 | 145.0% | -0.3074% | -1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00179 | 170.8% | -0.3052% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00146 | 151.2% | 0.2205% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2133% | -1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00072 | 295.4% | -0.2116% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00140 | 140.1% | -0.1956% | -0.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00174 | 112.4% | -0.1952% | -0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00174 | 108.0% | 0.1882% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 450% of the gross P&L (16% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.67% against -0.76%).
- Against the market: long side -0.55% a year (Sharpe -0.34), short side -0.22% (Sharpe -0.08; positive = its names lagged the market); long share 72%. Raw: long 7.33%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | -0.19% | -0.13 | 0.37 |
| mid | -6% | 0.04% | 0.03 | 0.34 |
| high | 81% | -0.62% | -0.40 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.093% | -12.2% | 2012 |
| SAGE@2014-07-18 | SAGE | 0.061% | -8.0% | 1623 |
| MGNX@2013-10-10 | MGNX | -0.058% | 7.7% | 1742 |
| BOOT@2014-10-30 | BOOT | 0.049% | -6.5% | 1471 |
| AMC@2013-12-18 | AMC | 0.049% | -6.4% | 1491 |
| NVAX@2004-01-02 | NVAX | -0.048% | 6.4% | 985 |
| STRP@2013-08-01 |  | 0.048% | -6.3% | 565 |
| AXSM@2015-11-19 | AXSM | -0.047% | 6.2% | 695 |
| SOLR@2008-07-24 |  | 0.046% | -6.1% | 500 |
| GLNG@2004-01-02 | GLNG | -0.045% | 6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00165 | 281.1% | 0.4632% | -6.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00174 | 199.7% | 0.3475% | -4.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00231 | 146.0% | 0.3371% | -4.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00208 | 151.2% | 0.3146% | -4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00168 | 171.6% | -0.2881% | 3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00214 | 130.4% | -0.2789% | 3.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00155 | 170.8% | -0.2640% | 3.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00181 | 145.0% | -0.2627% | 3.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00204 | 119.6% | -0.2436% | 3.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00206 | 109.7% | -0.2259% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.34 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **34,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
