# r2_ow38_cost_basis_overhang__p22_xpx

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; CGO at t-22, resid as __xpx.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.98 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.13 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 16% / 5% |
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 4.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.79 |
| Sharpe, net, traded one session later | 0.80 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 1.72% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 1.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.87 | 0.40 |
| residual Sharpe after momentum and reversal | 0.98 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 0.66 |
| rank IC x 100 | 0.41 | 0.58 |
| IC t-stat | 4.11 | 4.39 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.07 |
| Sharpe, gross, best-net half-life | 1.05 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 | 0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.05 | **0.98** | 0.16 | -0.01 | 0.11 |
| unsmoothed (h0) | 0.87 | 0.63 | 0.18 | 0.14 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.01 | 0.10 | -0.03 | -0.16 | 0.32 | -0.00 | 0.67 | 0.10 | -0.33 | -0.32 | -0.12 | -0.27 | 0.24 | 0.58 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.87 | 0.56% | 1.29% | 10.2% |
| 2 | 0.50 | 0.88 | 1.16% | 0.63% | 5.0% |
| 5 | 0.58 | 0.90 | 1.33% | 0.47% | 3.7% |
| 10 | 0.68 | 0.96 | 1.53% | 0.39% | 3.1% |
| 20 | 0.75 | 1.02 | 1.67% | 0.34% | 2.7% |
| 40 | 0.78 | 1.03 | 1.71% | 0.32% | 2.5% |
| 60 | 0.79 | 1.05 | 1.72% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.41 | 0.42 | 0.41 | 0.41 | 0.42 | 0.42 | 0.40 | 0.40 | 0.41 | 0.42 | 0.42 | 0.43 | 0.43 | 0.44 | 0.45 | 0.44 | 0.44 | 0.47 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.35 | 0.02 | -0.17 | -1.08 | 0.35 | 0.02 |
| 2013 | 0.19 | -0.12 | -0.47 | 0.65 | -0.23 | -0.12 | -0.47 |
| 2014 | 0.44 | 1.96 | 1.65 | 2.12 | 1.19 | 1.96 | 1.65 |
| 2015 | 0.14 | 2.58 | 2.24 | 1.74 | 0.83 | 2.58 | 2.24 |
| 2016 | -0.07 | 0.04 | -0.19 | -0.08 | -0.65 | 0.04 | -0.19 |
| 2017 | 0.56 | 1.64 | 1.38 | 1.66 | 0.90 | 1.64 | 1.38 |
| 2018 | 0.34 | 0.13 | -0.13 | 0.38 | -0.29 | 0.13 | -0.13 |
| 2019 | 0.73 | 0.98 | 0.69 | 0.44 | -0.29 | 0.98 | 0.69 |
| 2020 | 1.01 | 2.30 | 2.06 | 2.53 | 2.03 | 2.30 | 2.06 |
| 2021 | 0.57 | 0.87 | 0.69 | -0.15 | -0.61 | 0.87 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.05

- Top 1% of name-days: -40% of the gross P&L (16% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.38% against 2.28%).
- Against the market: long side 0.79% a year (Sharpe 0.57), short side 1.48% (Sharpe 0.76; positive = its names lagged the market); long share 35%. Raw: long 8.67%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.46% | 0.40 | 0.36 |
| mid | 51% | 1.16% | 0.98 | 0.34 |
| high | 29% | 0.66% | 0.54 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.060% | 2.6% | 1340 |
| GME@2004-01-02 | GME | 0.058% | 2.5% | 2285 |
| SM@2004-01-02 | SM | 0.056% | 2.4% | 2307 |
| CPE@2004-01-02 | CPE | 0.051% | 2.2% | 1426 |
| TGTX@2013-05-30 | TGTX | -0.051% | -2.2% | 1579 |
| ITMN@2004-01-02 |  | -0.050% | -2.2% | 691 |
| SDRL@2010-04-15 | SDRL | -0.050% | -2.2% | 1151 |
| MAXR@2017-10-10 | MAXR | -0.047% | -2.1% | 748 |
| ICPT@2012-10-11 | ICPT | 0.047% | 2.0% | 2014 |
| IMMU@2004-01-02 |  | 0.046% | 2.0% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00254 | 199.7% | 0.5063% | 2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00158 | 281.1% | 0.4430% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00194 | 170.8% | -0.3316% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00163 | 193.5% | -0.3163% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00195 | 145.0% | -0.2828% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00175 | 140.1% | -0.2452% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00150 | 151.2% | 0.2271% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00195 | 112.4% | -0.2194% | -1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00309 | 68.6% | -0.2122% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00179 | 112.2% | 0.2004% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: -48% of the gross P&L (16% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.17% against 2.10%).
- Against the market: long side 0.93% a year (Sharpe 0.54), short side 1.18% (Sharpe 0.53; positive = its names lagged the market); long share 44%. Raw: long 8.81%, short -6.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.62% | 0.47 | 0.36 |
| mid | 58% | 1.22% | 0.98 | 0.34 |
| high | 12% | 0.26% | 0.20 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.074% | 3.5% | 2011 |
| MAXR@2017-10-10 | MAXR | -0.066% | -3.1% | 748 |
| SAGE@2014-07-18 | SAGE | 0.061% | 2.9% | 1622 |
| CCXI@2012-02-08 | CCXI | -0.057% | -2.7% | 481 |
| AXSM@2015-11-19 | AXSM | -0.056% | -2.7% | 695 |
| OVAS@2013-04-30 | OVAS | 0.051% | 2.4% | 463 |
| UNT@2004-01-02 | UNT | -0.050% | -2.4% | 1929 |
| ITCI@2014-01-31 | ITCI | -0.047% | -2.3% | 1595 |
| TGTX@2013-05-30 | TGTX | -0.046% | -2.2% | 1579 |
| CPE@2004-01-02 | CPE | 0.046% | 2.2% | 1426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00207 | 199.7% | 0.4136% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00276 | 146.0% | 0.4023% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00135 | 281.1% | 0.3797% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00202 | 151.2% | 0.3057% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00099 | 295.4% | 0.2914% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00200 | 145.0% | -0.2900% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 230.9% | -0.2617% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00150 | 170.8% | -0.2560% | -1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00233 | 96.0% | -0.2239% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00188 | 112.4% | -0.2113% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.40 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **35,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
