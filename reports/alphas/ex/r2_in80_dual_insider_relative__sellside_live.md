# r2_in80_dual_insider_relative__sellside_live

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; a from sales only: a = clip(-dsV / max(STAKEV, $50,000)), 0 without one; score = sum of rel over owners, no position for names without one (long the companies not sold against the ones sold, within the same people).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.14 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.17 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -106% / 12% / 155% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0026 / -2.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / -0.76% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.06 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.25 | -0.15 |
| residual Sharpe after momentum and reversal | -0.14 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | -0.04 |
| rank IC x 100 | -0.26 | -0.32 |
| IC t-stat | -2.51 | -2.82 |
| P&L t-stat, gross, unsmoothed | -0.81 | -0.47 |
| Sharpe, gross, best-net half-life | -0.24 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.67 | -0.45 |
| best-net half-life | 40 | 40 |
| style R² | 0.23 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.21 | **-0.14** | -0.16 | 0.04 | 0.14 |
| unsmoothed (h0) | -0.25 | -0.16 | -0.17 | 0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.13 | -0.03 | 0.03 | 0.00 | -0.43 | 0.00 | -0.27 | -0.09 | 0.21 | 0.20 | 0.13 | 0.19 | -0.16 | 0.23 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.25 | -1.85% | 1.06% | 8.4% |
| 2 | -0.75 | -0.24 | -1.60% | 0.84% | 6.6% |
| 5 | -0.70 | -0.21 | -1.43% | 0.74% | 5.9% |
| 10 | -0.89 | -0.41 | -1.73% | 0.68% | 5.4% |
| 20 | -0.81 | -0.35 | -1.48% | 0.60% | 4.7% |
| 40 | -0.67 | -0.24 | -1.12% | 0.46% | 3.7% |
| 60 | -0.72 | -0.31 | -1.15% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.29 | -0.29 | -0.28 | -0.28 | -0.28 | -0.31 | -0.31 | -0.29 | -0.29 | -0.25 | -0.23 | -0.22 | -0.21 | -0.25 | -0.23 | -0.28 | -0.27 | -0.29 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 0.55 | -0.05 | 0.65 | -0.11 | 0.15 | -0.43 |
| 2013 | 0.47 | 1.24 | 0.58 | 1.90 | 1.04 | 0.21 | -0.30 |
| 2014 | -0.35 | -0.65 | -1.22 | -0.30 | -1.02 | -0.65 | -1.17 |
| 2015 | -0.80 | -0.51 | -1.02 | -0.35 | -0.99 | -0.59 | -1.06 |
| 2016 | -0.17 | -0.88 | -1.40 | -0.78 | -1.45 | -0.31 | -0.75 |
| 2017 | 0.15 | 1.24 | 0.69 | 1.45 | 0.75 | 0.86 | 0.37 |
| 2018 | -0.17 | 0.91 | 0.39 | 0.86 | 0.23 | 0.13 | -0.30 |
| 2019 | -0.66 | -1.56 | -2.05 | -1.92 | -2.52 | -0.93 | -1.34 |
| 2020 | -0.77 | -1.02 | -1.35 | -1.61 | -2.00 | -1.04 | -1.35 |
| 2021 | -0.03 | -0.30 | -0.74 | -0.53 | -1.09 | 0.35 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.21

- Top 1% of name-days: -106% of the gross P&L (12% of the absolute contributions); top 10 names: 155%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.35% against -0.43%).
- Against the market: long side 0.52% a year (Sharpe 0.29), short side -0.96% (Sharpe -0.43; positive = its names lagged the market); long share -118%. Raw: long 8.40%, short -8.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | -0.26% | -0.23 | 0.21 |
| mid | -63% | 0.27% | 0.20 | 0.32 |
| high | 102% | -0.44% | -0.33 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.156% | 36.2% | 557 |
| ICPT@2012-10-11 | ICPT | -0.141% | 32.6% | 382 |
| NVTA@2015-02-12 | NVTA | -0.096% | 22.2% | 398 |
| RNG@2013-09-27 | RNG | -0.095% | 22.0% | 1054 |
| FIVN@2014-04-04 | FIVN | -0.091% | 21.0% | 953 |
| ROG@2004-01-02 | ROG | -0.084% | 19.5% | 933 |
| DATA@2013-05-17 | DATA | -0.080% | 18.6% | 1040 |
| ROKU@2017-09-28 | ROKU | -0.080% | 18.5% | 411 |
| OIS@2004-01-02 | OIS | 0.077% | -17.9% | 285 |
| AM@2014-11-05 | AM | 0.077% | -17.9% | 524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00255 | 281.1% | -0.7167% | 16.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00398 | 134.8% | -0.5362% | 12.4% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00824 | -60.6% | 0.4992% | -11.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00442 | -89.9% | -0.3972% | 9.2% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00372 | 103.9% | -0.3863% | 9.0% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00645 | 59.0% | -0.3802% | 8.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00415 | 88.3% | 0.3662% | -8.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00434 | -81.4% | -0.3532% | 8.2% | yes |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.00696 | -50.7% | 0.3527% | -8.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00374 | 92.7% | -0.3465% | 8.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: -73% of the gross P&L (12% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.43% against -0.54%).
- Against the market: long side 0.39% a year (Sharpe 0.21), short side -0.94% (Sharpe -0.41; positive = its names lagged the market); long share -70%. Raw: long 8.27%, short -8.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | -0.36% | -0.28 | 0.21 |
| mid | -73% | 0.39% | 0.27 | 0.32 |
| high | 106% | -0.58% | -0.40 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.215% | 39.8% | 463 |
| ICPT@2012-10-11 | ICPT | -0.139% | 25.7% | 325 |
| RNG@2013-09-27 | RNG | -0.107% | 19.8% | 946 |
| OIS@2004-01-02 | OIS | 0.103% | -19.0% | 255 |
| FIVN@2014-04-04 | FIVN | -0.089% | 16.5% | 896 |
| AM@2014-11-05 | AM | 0.083% | -15.3% | 505 |
| ROG@2004-01-02 | ROG | -0.079% | 14.6% | 829 |
| ROKU@2017-09-28 | ROKU | -0.076% | 14.0% | 378 |
| DATA@2013-05-17 | DATA | -0.075% | 13.9% | 980 |
| NVTA@2015-02-12 | NVTA | -0.072% | 13.3% | 368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00256 | 281.1% | -0.7207% | 13.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00501 | 134.8% | -0.6750% | 12.5% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00877 | -60.6% | 0.5310% | -9.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00457 | 103.9% | -0.4748% | 8.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00522 | 88.3% | 0.4609% | -8.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00492 | 92.7% | -0.4566% | 8.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00505 | -89.9% | -0.4538% | 8.4% | yes |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.00786 | -50.7% | 0.3988% | -7.4% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00660 | 59.0% | -0.3889% | 7.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00453 | -81.4% | -0.3685% | 6.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | 0.01 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **89,553**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
