# r2_in80_dual_insider_relative__ns_sell

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies), where the owner is a net seller elsewhere (rel > 0); score = its sum over owners.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 392% / 19% / 40% |
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -1.07 |
| IC t-stat (Newey-West, 10 lags) | -3.68 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0031 / -1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.39 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.51 | 0.34 |
| residual Sharpe after momentum and reversal | 0.54 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.41 |
| rank IC x 100 | -0.42 | -0.17 |
| IC t-stat | -3.68 | -1.74 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.10 |
| Sharpe, gross, best-net half-life | 0.41 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.01 |
| best-net half-life | 40 | 60 |
| style R² | 0.04 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.54** | -0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.54 | -0.02 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.09 | 0.00 | -0.01 | 0.06 | -0.08 | 0.07 | -0.05 | -0.01 | 0.01 | 0.02 | 0.01 | 0.09 | -0.03 | 0.04 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.51 | -0.28% | 0.66% | 5.3% |
| 2 | -0.12 | 0.48 | -0.15% | 0.51% | 4.0% |
| 5 | -0.12 | 0.43 | -0.15% | 0.45% | 3.5% |
| 10 | -0.13 | 0.40 | -0.16% | 0.40% | 3.2% |
| 20 | -0.12 | 0.40 | -0.14% | 0.36% | 2.9% |
| 40 | -0.08 | 0.41 | -0.10% | 0.31% | 2.5% |
| 60 | -0.09 | 0.39 | -0.10% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.43 | -0.45 | -0.45 | -0.42 | -0.42 | -0.43 | -0.45 | -0.44 | -0.46 | -0.45 | -0.44 | -0.44 | -0.45 | -0.46 | -0.45 | -0.44 | -0.45 | -0.47 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 1.12 | 0.36 | 1.12 | 0.36 | 0.69 | 0.17 |
| 2013 | -0.21 | 1.63 | 0.65 | 1.63 | 0.65 | 0.67 | 0.03 |
| 2014 | -0.46 | 2.22 | 1.31 | 2.22 | 1.31 | -0.09 | -0.65 |
| 2015 | -0.41 | 0.73 | -0.02 | 0.73 | -0.02 | -0.78 | -1.30 |
| 2016 | 0.07 | -1.10 | -1.81 | -1.10 | -1.81 | 0.25 | -0.27 |
| 2017 | -0.70 | 1.11 | 0.34 | 1.11 | 0.34 | 2.02 | 1.50 |
| 2018 | -0.48 | 2.10 | 1.38 | 2.10 | 1.38 | 0.89 | 0.39 |
| 2019 | -0.83 | -2.58 | -3.35 | -2.58 | -3.35 | -1.24 | -1.69 |
| 2020 | -0.69 | 0.44 | -0.13 | 0.44 | -0.13 | 0.92 | 0.50 |
| 2021 | -0.17 | 0.25 | -0.43 | 0.25 | -0.43 | 0.76 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 392% of the gross P&L (19% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.65% against 0.64%).
- Against the market: long side 0.70% a year (Sharpe 0.52), short side -0.08% (Sharpe -0.11; positive = its names lagged the market); long share 113%. Raw: long 8.58%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | -0.29% | -0.30 | 0.25 |
| mid | 127% | 0.81% | 0.79 | 0.32 |
| high | 19% | 0.12% | 0.15 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.083% | 13.0% | 2285 |
| BE@2018-07-25 | BE | 0.062% | 9.8% | 547 |
| LSCC@2004-01-02 | LSCC | 0.059% | 9.3% | 1933 |
| SCSS@2004-01-02 | SNBR | 0.057% | 9.0% | 2517 |
| EDMC@2009-10-02 | EDMC | -0.050% | -7.8% | 147 |
| SAGE@2014-07-18 | SAGE | 0.046% | 7.2% | 1638 |
| TROX@2012-06-18 | TROX | -0.045% | -7.1% | 1658 |
| BLNK@2018-02-14 | BLNK | 0.044% | 7.0% | 336 |
| CCw@2015-06-19 | CC | -0.042% | -6.6% | 1385 |
| BLMN@2012-08-08 | BLMN | 0.042% | 6.6% | 2120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00358 | 88.3% | 0.3163% | 5.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00299 | -89.9% | -0.2683% | -4.2% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00176 | 134.8% | 0.2373% | 3.7% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00299 | 75.0% | 0.2244% | 3.5% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.00377 | 58.5% | 0.2202% | 3.5% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00270 | 81.4% | 0.2198% | 3.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00268 | -81.4% | -0.2180% | -3.4% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00269 | -72.0% | -0.1936% | -3.0% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | 0.00325 | 58.6% | 0.1907% | 3.0% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00321 | 59.0% | 0.1892% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.29 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **89,175**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
