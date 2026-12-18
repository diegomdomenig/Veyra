# r2_ow38_cost_basis_overhang__xpx_minh3

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, at least 3 live holders.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.97 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.09 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -49% / 16% / 1% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.10 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.76 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 1.65% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 1.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.53 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.88 | 0.42 |
| residual Sharpe after momentum and reversal | 0.97 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.62 |
| rank IC x 100 | 0.40 | 0.58 |
| IC t-stat | 4.10 | 4.53 |
| P&L t-stat, gross, unsmoothed | 2.38 | 1.16 |
| Sharpe, gross, best-net half-life | 1.02 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.76 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.02 | **0.97** | 0.16 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.88 | 0.68 | 0.17 | 0.10 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | -0.02 | 0.10 | -0.03 | -0.16 | 0.32 | 0.01 | 0.67 | 0.08 | -0.34 | -0.33 | -0.12 | -0.28 | 0.23 | 0.58 | 0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.88 | 0.54% | 1.27% | 10.1% |
| 2 | 0.52 | 0.90 | 1.19% | 0.62% | 4.9% |
| 5 | 0.59 | 0.91 | 1.35% | 0.46% | 3.7% |
| 10 | 0.67 | 0.95 | 1.50% | 0.39% | 3.1% |
| 20 | 0.73 | 1.00 | 1.62% | 0.34% | 2.7% |
| 40 | 0.75 | 1.01 | 1.64% | 0.32% | 2.5% |
| 60 | 0.76 | 1.02 | 1.65% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.41 | 0.40 | 0.41 | 0.41 | 0.41 | 0.40 | 0.41 | 0.41 | 0.41 | 0.40 | 0.41 | 0.42 | 0.42 | 0.43 | 0.43 | 0.44 | 0.47 | 0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.50 | 0.17 | -0.23 | -1.12 | 0.50 | 0.17 |
| 2013 | 0.17 | -0.02 | -0.37 | 0.30 | -0.57 | -0.02 | -0.37 |
| 2014 | 0.42 | 2.17 | 1.85 | 2.28 | 1.35 | 2.17 | 1.85 |
| 2015 | 0.06 | 2.32 | 1.99 | 1.54 | 0.66 | 2.32 | 1.99 |
| 2016 | -0.06 | 0.03 | -0.19 | 0.17 | -0.40 | 0.03 | -0.19 |
| 2017 | 0.57 | 1.65 | 1.38 | 1.88 | 1.13 | 1.65 | 1.38 |
| 2018 | 0.31 | 0.15 | -0.11 | 0.19 | -0.49 | 0.15 | -0.11 |
| 2019 | 0.76 | 0.97 | 0.68 | 0.46 | -0.27 | 0.97 | 0.68 |
| 2020 | 1.05 | 2.21 | 1.96 | 2.67 | 2.13 | 2.21 | 1.96 |
| 2021 | 0.55 | 0.67 | 0.49 | -0.13 | -0.59 | 0.67 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.02

- Top 1% of name-days: -49% of the gross P&L (16% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.29% against 2.21%).
- Against the market: long side 0.67% a year (Sharpe 0.48), short side 1.53% (Sharpe 0.77; positive = its names lagged the market); long share 30%. Raw: long 8.54%, short -6.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.40% | 0.36 | 0.36 |
| mid | 54% | 1.19% | 1.02 | 0.34 |
| high | 28% | 0.61% | 0.52 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.058% | 2.6% | 1340 |
| SM@2004-01-02 | SM | 0.055% | 2.5% | 2307 |
| GME@2004-01-02 | GME | 0.053% | 2.4% | 2285 |
| MAXR@2017-10-10 | MAXR | -0.053% | -2.4% | 748 |
| CPE@2004-01-02 | CPE | 0.051% | 2.3% | 1426 |
| AXSM@2015-11-19 | AXSM | -0.050% | -2.3% | 695 |
| ITMN@2004-01-02 |  | -0.050% | -2.3% | 691 |
| TGTX@2013-05-30 | TGTX | -0.048% | -2.2% | 1579 |
| SDRL@2010-04-15 | SDRL | -0.048% | -2.2% | 1151 |
| NFLX@2004-01-02 | NFLX | 0.045% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00255 | 199.7% | 0.5084% | 2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00133 | 281.1% | 0.3735% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00188 | 170.8% | -0.3216% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00204 | 145.0% | -0.2953% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00152 | 193.5% | -0.2938% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00152 | 151.2% | 0.2299% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00191 | 112.4% | -0.2152% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00187 | 108.0% | 0.2016% | 0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00178 | 112.2% | 0.1997% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00162 | 121.7% | 0.1971% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: -65% of the gross P&L (16% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 2.05% against 2.06%).
- Against the market: long side 0.87% a year (Sharpe 0.49), short side 1.19% (Sharpe 0.53; positive = its names lagged the market); long share 42%. Raw: long 8.76%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.52% | 0.42 | 0.36 |
| mid | 58% | 1.20% | 0.94 | 0.34 |
| high | 17% | 0.34% | 0.27 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.071% | 3.4% | 2011 |
| MAXR@2017-10-10 | MAXR | -0.063% | -3.1% | 748 |
| AXSM@2015-11-19 | AXSM | -0.058% | -2.8% | 695 |
| OVAS@2013-04-30 | OVAS | 0.057% | 2.8% | 463 |
| SAGE@2014-07-18 | SAGE | 0.056% | 2.7% | 1622 |
| ENDP@2004-01-02 | ENDP | 0.052% | 2.5% | 1948 |
| CWEI@2004-01-02 |  | 0.050% | 2.4% | 1337 |
| PBYI@2012-10-19 | PBYI | 0.050% | 2.4% | 1951 |
| CCXI@2012-02-08 | CCXI | -0.050% | -2.4% | 481 |
| TUSK@2016-10-14 | TUSK | -0.045% | -2.2% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00201 | 199.7% | 0.4018% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00228 | 146.0% | 0.3330% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00109 | 295.4% | 0.3220% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00105 | 281.1% | 0.2939% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00202 | 145.0% | -0.2933% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00193 | 151.2% | 0.2914% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00167 | 170.8% | -0.2860% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00170 | 121.7% | 0.2073% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00213 | 96.0% | -0.2044% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00179 | 112.2% | 0.2011% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.38 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **35,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
