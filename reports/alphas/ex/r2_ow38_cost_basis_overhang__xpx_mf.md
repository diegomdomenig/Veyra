# r2_ow38_cost_basis_overhang__xpx_mf

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, mutual-fund advisers only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.78 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.93 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 15% / 8% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 3.94 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.42 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.82 | 0.38 |
| residual Sharpe after momentum and reversal | 0.78 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.52 |
| rank IC x 100 | 0.33 | 0.51 |
| IC t-stat | 3.94 | 4.39 |
| P&L t-stat, gross, unsmoothed | 2.27 | 1.06 |
| Sharpe, gross, best-net half-life | 0.85 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.23 |
| best-net half-life | 40 | 60 |
| style R² | 0.46 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.85 | **0.78** | 0.10 | -0.00 | 0.06 |
| unsmoothed (h0) | 0.82 | 0.62 | 0.11 | 0.10 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | -0.04 | 0.11 | -0.04 | -0.15 | 0.24 | 0.00 | 0.59 | 0.07 | -0.33 | -0.27 | -0.10 | -0.22 | 0.18 | 0.46 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.82 | 0.29% | 1.12% | 8.9% |
| 2 | 0.39 | 0.81 | 0.77% | 0.58% | 4.6% |
| 5 | 0.42 | 0.77 | 0.82% | 0.44% | 3.5% |
| 10 | 0.46 | 0.78 | 0.89% | 0.37% | 3.0% |
| 20 | 0.54 | 0.84 | 1.02% | 0.33% | 2.7% |
| 40 | 0.55 | 0.85 | 1.02% | 0.31% | 2.5% |
| 60 | 0.54 | 0.84 | 0.99% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.34 | 0.34 | 0.34 | 0.34 | 0.35 | 0.35 | 0.35 | 0.35 | 0.34 | 0.35 | 0.34 | 0.35 | 0.36 | 0.36 | 0.37 | 0.36 | 0.37 | 0.39 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.06 | 0.67 | 0.65 | -0.21 | 1.06 | 0.67 |
| 2013 | -0.02 | -0.74 | -1.14 | -0.48 | -1.35 | -0.74 | -1.14 |
| 2014 | 0.18 | 1.29 | 0.93 | 1.35 | 0.50 | 1.29 | 0.93 |
| 2015 | -0.05 | 1.39 | 1.01 | 0.99 | 0.11 | 1.39 | 1.01 |
| 2016 | -0.01 | -0.23 | -0.49 | 0.21 | -0.39 | -0.23 | -0.49 |
| 2017 | 0.58 | 2.01 | 1.71 | 1.71 | 0.97 | 2.01 | 1.71 |
| 2018 | 0.40 | -0.37 | -0.65 | 0.02 | -0.70 | -0.37 | -0.65 |
| 2019 | 0.79 | 2.05 | 1.70 | 1.73 | 0.89 | 2.05 | 1.70 |
| 2020 | 0.70 | 1.39 | 1.10 | 2.40 | 1.82 | 1.39 | 1.10 |
| 2021 | 0.45 | 0.90 | 0.68 | -0.30 | -0.81 | 0.90 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.85

- Top 1% of name-days: -63% of the gross P&L (15% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.68% against 1.58%).
- Against the market: long side 0.88% a year (Sharpe 0.69), short side 0.69% (Sharpe 0.41; positive = its names lagged the market); long share 56%. Raw: long 8.75%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.18% | 0.17 | 0.34 |
| mid | 58% | 0.91% | 0.86 | 0.34 |
| high | 31% | 0.49% | 0.47 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.078% | 5.0% | 2285 |
| STRP@2013-08-01 |  | 0.075% | 4.8% | 395 |
| X@2004-01-02 | X | -0.067% | -4.2% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.066% | -4.2% | 985 |
| CLVS@2011-11-16 | CLVS | 0.058% | 3.7% | 1868 |
| MAXR@2017-10-10 | MAXR | -0.057% | -3.6% | 748 |
| CPE@2004-01-02 | CPE | 0.052% | 3.3% | 1325 |
| ITMN@2004-01-02 |  | -0.045% | -2.9% | 691 |
| BLUE@2013-06-19 | BLUE | 0.045% | 2.9% | 1868 |
| RH@2012-11-02 | RH | 0.045% | 2.8% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00143 | 295.4% | 0.4219% | 2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00191 | 170.8% | -0.3264% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00162 | 193.5% | -0.3141% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00205 | 145.0% | -0.2978% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00167 | 151.2% | 0.2518% | 1.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00188 | 92.8% | -0.1747% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00150 | 114.4% | 0.1717% | 1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00217 | 70.5% | -0.1532% | -1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00158 | 96.0% | -0.1520% | -1.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00158 | 95.1% | -0.1504% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: -50% of the gross P&L (16% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.64% against 1.66%).
- Against the market: long side 1.13% a year (Sharpe 0.68), short side 0.54% (Sharpe 0.28; positive = its names lagged the market); long share 68%. Raw: long 9.01%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.44% | 0.39 | 0.34 |
| mid | 61% | 1.01% | 0.88 | 0.34 |
| high | 13% | 0.21% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.069% | 4.1% | 1951 |
| STRP@2013-08-01 |  | 0.061% | 3.7% | 249 |
| MAXR@2017-10-10 | MAXR | -0.060% | -3.6% | 748 |
| CCXI@2012-02-08 | CCXI | -0.056% | -3.4% | 481 |
| NVAX@2004-01-02 | NVAX | -0.052% | -3.1% | 985 |
| X@2004-01-02 | X | -0.051% | -3.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.050% | -3.0% | 2325 |
| GME@2004-01-02 | GME | 0.049% | 2.9% | 2227 |
| AMC@2013-12-18 | AMC | 0.048% | 2.9% | 1331 |
| OVAS@2013-04-30 | OVAS | 0.047% | 2.8% | 325 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00201 | 295.4% | 0.5944% | 3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00240 | 146.0% | 0.3509% | 2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00178 | 170.8% | -0.3040% | -1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00198 | 145.0% | -0.2867% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00150 | 151.2% | 0.2267% | 1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00233 | 96.0% | -0.2240% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1666% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00146 | 112.2% | 0.1636% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00135 | 114.4% | 0.1539% | 0.9% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00198 | 76.6% | 0.1517% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.31 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **35,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
