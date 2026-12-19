# r2_in80_dual_insider_relative__notsold

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the not-traded leg only: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners (doubt test).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 20% / 2% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.30 |
| IC t-stat (Newey-West, 10 lags) | -0.97 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.53 |
| residual Sharpe after momentum and reversal | 0.51 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.52 |
| rank IC x 100 | -0.09 | -0.12 |
| IC t-stat | -0.97 | -1.40 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.65 |
| Sharpe, gross, best-net half-life | 0.41 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | 0.01 |
| best-net half-life | 40 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.51** | 0.03 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.48 | 0.51 | 0.03 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.02 | 0.05 | -0.03 | 0.00 | 0.11 | 0.08 | 0.16 | 0.01 | -0.14 | -0.14 | -0.15 | -0.10 | 0.08 | 0.06 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.48 | -0.42% | 0.84% | 6.6% |
| 2 | -0.20 | 0.43 | -0.28% | 0.63% | 5.0% |
| 5 | -0.19 | 0.38 | -0.26% | 0.55% | 4.3% |
| 10 | -0.17 | 0.37 | -0.23% | 0.48% | 3.8% |
| 20 | -0.11 | 0.40 | -0.14% | 0.42% | 3.3% |
| 40 | -0.05 | 0.41 | -0.07% | 0.35% | 2.8% |
| 60 | -0.06 | 0.39 | -0.07% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.10 | -0.08 | -0.05 | -0.07 | -0.07 | -0.07 | -0.08 | -0.12 | -0.14 | -0.12 | -0.10 | -0.13 | -0.14 | -0.10 | -0.09 | -0.12 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.04 | 0.22 | 1.04 | 0.22 | 1.10 | 0.57 |
| 2013 | 0.05 | 0.80 | -0.24 | 0.80 | -0.24 | -0.62 | -1.26 |
| 2014 | -0.18 | 1.81 | 0.82 | 1.81 | 0.82 | -0.08 | -0.65 |
| 2015 | 0.35 | 0.41 | -0.47 | 0.41 | -0.47 | -0.82 | -1.33 |
| 2016 | -0.46 | -0.89 | -1.69 | -0.89 | -1.69 | -0.76 | -1.24 |
| 2017 | -0.26 | 1.69 | 0.84 | 1.69 | 0.84 | 2.05 | 1.58 |
| 2018 | -0.20 | 2.02 | 1.25 | 2.02 | 1.25 | 1.31 | 0.83 |
| 2019 | -0.36 | -2.49 | -3.33 | -2.49 | -3.33 | -0.56 | -1.03 |
| 2020 | -0.33 | 0.54 | -0.01 | 0.54 | -0.01 | 1.03 | 0.68 |
| 2021 | 0.25 | 0.33 | -0.39 | 0.33 | -0.39 | 0.82 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 94% of the gross P&L (20% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.64% against 0.67%).
- Against the market: long side 0.49% a year (Sharpe 0.42), short side 0.18% (Sharpe 0.17; positive = its names lagged the market); long share 73%. Raw: long 8.37%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | -0.13% | -0.14 | 0.25 |
| mid | 110% | 0.74% | 0.78 | 0.32 |
| high | 10% | 0.06% | 0.08 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.061% | 9.1% | 2285 |
| BE@2018-07-25 | BE | 0.055% | 8.2% | 547 |
| LINTA@2006-05-10 | QRTEA | -0.052% | -7.8% | 2497 |
| INCY@2004-01-02 | INCY | -0.051% | -7.6% | 2517 |
| USCR@2011-02-01 |  | 0.050% | 7.4% | 1490 |
| SGEN@2004-01-02 | SGEN | -0.049% | -7.3% | 2517 |
| OMI@2004-01-02 | OMI | 0.048% | 7.2% | 2367 |
| STMP@2004-01-02 |  | -0.048% | -7.1% | 2475 |
| LSCC@2004-01-02 | LSCC | 0.047% | 7.0% | 1933 |
| AR@2013-10-10 | AR | -0.047% | -7.0% | 1467 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00321 | 88.3% | 0.2834% | 4.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00190 | 146.0% | -0.2768% | -4.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00273 | -89.9% | -0.2453% | -3.7% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00200 | 112.2% | -0.2240% | -3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00165 | 134.8% | 0.2229% | 3.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00295 | -72.0% | 0.2125% | 3.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00249 | 81.4% | 0.2029% | 3.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00242 | -81.4% | -0.1967% | -2.9% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00173 | 103.9% | 0.1800% | 2.7% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00300 | 59.0% | 0.1773% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.01 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **88,923**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
