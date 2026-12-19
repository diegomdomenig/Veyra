# r2_in80_dual_insider_relative__ns_w252

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 252; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners (plateau check).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.60 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.60 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 107% / 14% / 34% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 63% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.18% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.65 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.65 |
| residual Sharpe after momentum and reversal | 0.60 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.68 |
| rank IC x 100 | -0.03 | -0.07 |
| IC t-stat | -0.58 | -1.08 |
| P&L t-stat, gross, unsmoothed | 1.58 | 2.00 |
| Sharpe, gross, best-net half-life | 0.53 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.54 | **0.60** | 0.03 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.51 | 0.64 | 0.02 | -0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.06 | 0.00 | 0.03 | -0.04 | 0.03 | 0.11 | 0.17 | 0.10 | 0.05 | -0.14 | -0.10 | -0.13 | -0.07 | 0.06 | 0.07 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.51 | -0.13% | 0.44% | 3.5% |
| 2 | -0.04 | 0.51 | -0.04% | 0.36% | 2.8% |
| 5 | -0.04 | 0.49 | -0.04% | 0.33% | 2.6% |
| 10 | -0.03 | 0.49 | -0.03% | 0.31% | 2.4% |
| 20 | 0.01 | 0.51 | 0.01% | 0.29% | 2.3% |
| 40 | 0.06 | 0.54 | 0.06% | 0.27% | 2.1% |
| 60 | 0.07 | 0.53 | 0.07% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.04 | -0.04 | -0.05 | -0.03 | -0.04 | -0.03 | -0.04 | -0.03 | -0.03 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.03 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.62 | 0.11 | 0.05 | -0.70 | 0.70 | 0.20 |
| 2013 | -0.15 | -0.46 | -1.03 | -0.13 | -0.94 | -0.30 | -0.85 |
| 2014 | -0.09 | 0.23 | -0.35 | 1.12 | 0.36 | 0.02 | -0.55 |
| 2015 | 0.15 | -0.45 | -0.98 | -0.76 | -1.48 | -0.32 | -0.85 |
| 2016 | -0.04 | -0.22 | -0.74 | -0.49 | -1.18 | -0.20 | -0.71 |
| 2017 | -0.06 | 2.08 | 1.58 | 1.57 | 0.86 | 2.25 | 1.77 |
| 2018 | 0.03 | 1.75 | 1.28 | 1.80 | 1.18 | 1.71 | 1.26 |
| 2019 | -0.38 | -2.13 | -2.61 | -1.90 | -2.53 | -2.36 | -2.83 |
| 2020 | -0.01 | 1.28 | 0.91 | 1.37 | 0.93 | 1.27 | 0.90 |
| 2021 | 0.02 | 2.01 | 1.53 | 1.88 | 1.25 | 1.85 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.54

- Top 1% of name-days: 107% of the gross P&L (14% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.61% against 0.58%).
- Against the market: long side 0.78% a year (Sharpe 0.89), short side -0.21% (Sharpe -0.28; positive = its names lagged the market); long share 136%. Raw: long 8.65%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.17% | -0.25 | 0.26 |
| mid | 40% | 0.23% | 0.28 | 0.33 |
| high | 90% | 0.52% | 0.73 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.082% | 14.1% | 2285 |
| SGMS@2004-01-02 | SGMS | -0.049% | -8.4% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.043% | 7.5% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.043% | 7.4% | 1826 |
| TUP@2004-01-02 | TUP | 0.038% | 6.5% | 2368 |
| SKYW@2004-01-02 | SKYW | 0.037% | 6.4% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.037% | 6.4% | 1933 |
| STMP@2004-01-02 |  | -0.036% | -6.2% | 2475 |
| NCR@2004-01-02 | NCR | 0.036% | 6.2% | 2517 |
| MUR@2004-01-02 | MUR | -0.036% | -6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00166 | 145.0% | -0.2401% | -4.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00169 | 134.8% | 0.2273% | 3.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00126 | 171.6% | 0.2155% | 3.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00158 | 120.1% | -0.1893% | -3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00127 | 130.4% | 0.1655% | 2.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00169 | 92.7% | 0.1569% | 2.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00150 | 103.9% | 0.1562% | 2.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00133 | 112.2% | -0.1494% | -2.6% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00156 | 84.4% | 0.1314% | 2.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00121 | 103.9% | 0.1257% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 139% of the gross P&L (15% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.57% against 0.56%).
- Against the market: long side 0.70% a year (Sharpe 0.78), short side -0.14% (Sharpe -0.17; positive = its names lagged the market); long share 125%. Raw: long 8.57%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.21% | -0.28 | 0.26 |
| mid | 41% | 0.23% | 0.30 | 0.32 |
| high | 96% | 0.54% | 0.83 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.067% | 11.9% | 2285 |
| NCR@2004-01-02 | NCR | 0.044% | 7.8% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.041% | 7.4% | 1826 |
| NFLX@2004-01-02 | NFLX | 0.041% | 7.2% | 2517 |
| CLF@2004-01-02 | CLF | 0.035% | 6.2% | 2223 |
| TEN@2004-01-02 | TEN | 0.034% | 6.1% | 2181 |
| ACAD@2004-05-27 | ACAD | -0.034% | -6.0% | 2245 |
| SGMS@2004-01-02 | SGMS | -0.033% | -5.9% | 2517 |
| STMP@2004-01-02 |  | -0.032% | -5.8% | 2475 |
| AVM@2004-01-02 |  | -0.032% | -5.8% | 2244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00151 | 145.0% | -0.2193% | -3.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00154 | 120.1% | -0.1853% | -3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00126 | 146.0% | -0.1833% | -3.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00134 | 134.8% | 0.1805% | 3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00105 | 171.6% | 0.1802% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1728% | 3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 130.4% | 0.1452% | 2.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00150 | 88.3% | 0.1327% | 2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1320% | 2.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00115 | 112.2% | -0.1287% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.01 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **89,973**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
