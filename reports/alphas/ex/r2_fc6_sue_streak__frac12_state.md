# r2_fc6_sue_streak__frac12_state

__frac12 as a state signal: kept until the next release replaces it.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.83 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 2.60 |
| IC t-stat (Newey-West, 10 lags) | 7.78 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 15% |
| event IC (scored names only), mean / t-stat | 0.0068 / 7.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.70 | 0.38 |
| residual Sharpe after momentum and reversal | 0.62 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.59 |
| rank IC x 100 | 0.62 | 0.81 |
| IC t-stat | 7.78 | 7.27 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.19 |
| Sharpe, gross, best-net half-life | 0.73 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.25 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.62** | 0.08 | 0.02 | 0.07 |
| unsmoothed (h0) | 0.70 | 0.53 | 0.10 | 0.04 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | -0.07 | 0.08 | -0.03 | -0.01 | 0.24 | -0.05 | 0.33 | 0.04 | -0.13 | -0.20 | 0.15 | -0.13 | 0.14 | 0.25 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.70 | 0.38% | 0.33% | 2.6% |
| 2 | 0.27 | 0.67 | 0.37% | 0.29% | 2.3% |
| 5 | 0.26 | 0.65 | 0.35% | 0.28% | 2.2% |
| 10 | 0.26 | 0.65 | 0.35% | 0.27% | 2.1% |
| 20 | 0.28 | 0.67 | 0.37% | 0.26% | 2.1% |
| 40 | 0.32 | 0.70 | 0.42% | 0.26% | 2.0% |
| 60 | 0.35 | 0.73 | 0.46% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.61 | 0.60 | 0.59 | 0.58 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.58 | 0.58 | 0.57 | 0.56 | 0.55 | 0.55 | 0.55 | 0.55 | 0.54 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.83 | 0.54 | 0.14 | 0.89 | 0.44 | 0.54 | 0.14 |
| 2013 | 0.65 | 1.10 | 0.57 | 0.64 | 0.05 | 1.10 | 0.57 |
| 2014 | 0.40 | 0.14 | -0.28 | 0.28 | -0.21 | 0.14 | -0.28 |
| 2015 | 1.00 | 2.28 | 1.84 | 2.45 | 1.98 | 2.28 | 1.84 |
| 2016 | 0.28 | -0.50 | -0.90 | -0.33 | -0.75 | -0.50 | -0.90 |
| 2017 | 1.09 | 1.41 | 1.00 | 1.55 | 1.09 | 1.41 | 1.00 |
| 2018 | 0.54 | 1.14 | 0.78 | 1.02 | 0.61 | 1.14 | 0.78 |
| 2019 | 0.48 | 0.59 | 0.21 | 0.01 | -0.43 | 0.59 | 0.21 |
| 2020 | 0.05 | -0.19 | -0.56 | -0.37 | -0.73 | -0.19 | -0.56 |
| 2021 | 0.92 | 1.38 | 1.06 | 1.54 | 1.19 | 1.38 | 1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: -64% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.05% against 0.96%).
- Against the market: long side 0.82% a year (Sharpe 0.80), short side 0.15% (Sharpe 0.16; positive = its names lagged the market); long share 85%. Raw: long 8.68%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.36% | 0.47 | 0.29 |
| mid | 49% | 0.47% | 0.57 | 0.32 |
| high | 14% | 0.13% | 0.16 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.068% | -7.1% | 2517 |
| GME@2004-01-02 | GME | -0.057% | -6.0% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.055% | 5.7% | 985 |
| NFLX@2004-01-02 | NFLX | 0.051% | 5.3% | 2512 |
| CRM@2004-06-23 | CRM | -0.047% | -4.9% | 2517 |
| GMCR@2004-01-02 |  | 0.040% | 4.2% | 920 |
| BOOT@2014-10-30 | BOOT | 0.035% | 3.7% | 1303 |
| W@2014-10-02 | W | -0.035% | -3.7% | 1295 |
| MU@2004-01-02 | MU | -0.035% | -3.6% | 2329 |
| ATKR@2016-06-10 | ATKR | 0.035% | 3.6% | 983 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1666% | -1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1391% | 1.5% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00617 | 22.1% | 0.1362% | 1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00134 | 101.1% | 0.1357% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00100 | 134.8% | -0.1348% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00074 | 170.8% | -0.1270% | -1.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00144 | 87.3% | 0.1258% | 1.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00136 | 92.4% | 0.1257% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00097 | 121.7% | -0.1184% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00101 | 112.2% | -0.1136% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.70

- Top 1% of name-days: -64% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.07% against 0.96%).
- Against the market: long side 0.78% a year (Sharpe 0.75), short side 0.18% (Sharpe 0.19; positive = its names lagged the market); long share 82%. Raw: long 8.66%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.36% | 0.47 | 0.29 |
| mid | 50% | 0.48% | 0.58 | 0.32 |
| high | 13% | 0.12% | 0.14 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.065% | -6.7% | 2517 |
| GME@2004-01-02 | GME | -0.062% | -6.5% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.049% | 5.1% | 2512 |
| CRM@2004-06-23 | CRM | -0.046% | -4.8% | 2517 |
| MU@2004-01-02 | MU | -0.039% | -4.0% | 2329 |
| CROX@2006-02-08 | CROX | 0.038% | 3.9% | 2125 |
| GMCR@2004-01-02 |  | 0.038% | 3.9% | 920 |
| NVAX@2004-01-02 | NVAX | 0.037% | 3.9% | 985 |
| SGMS@2004-01-02 | SGMS | -0.036% | -3.7% | 2366 |
| W@2014-10-02 | W | -0.035% | -3.6% | 1295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1554% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00109 | 134.8% | -0.1473% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00105 | 130.0% | 0.1367% | 1.4% |  |
| 2012-01-26 | NFLX@2004-01-02 | NFLX | 0.00607 | 22.1% | 0.1339% | 1.4% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00130 | 101.1% | 0.1318% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00090 | 145.0% | 0.1302% | 1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00124 | 103.9% | -0.1293% | -1.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00135 | 87.3% | 0.1181% | 1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00105 | 112.2% | -0.1181% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00038 | 295.4% | -0.1121% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.70 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **30,872**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
