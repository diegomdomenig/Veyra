# r2_fc1_growth_accel_sur__decay

Unscaled revenue acceleration decayed linearly to 0 over 60 sessions from the release (DECAY of D6: fresh news weighs most).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 12% / -20% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.70 |
| IC t-stat (Newey-West, 10 lags) | 5.15 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0038 / 5.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.71 |
| residual Sharpe after momentum and reversal | 0.71 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.69 |
| rank IC x 100 | 0.37 | 0.43 |
| IC t-stat | 5.15 | 4.98 |
| P&L t-stat, gross, unsmoothed | 2.35 | 2.19 |
| Sharpe, gross, best-net half-life | 0.49 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | -0.00 |
| best-net half-life | 60 | 40 |
| style R² | 0.37 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.71** | 0.10 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.77 | 0.71 | 0.10 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.10 | 0.03 | -0.02 | -0.00 | -0.07 | 0.56 | -0.01 | 0.08 | 0.17 | -0.19 | -0.20 | -0.13 | -0.08 | 0.14 | 0.37 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.77 | -0.23% | 1.02% | 8.1% |
| 2 | -0.20 | 0.55 | -0.26% | 0.75% | 6.0% |
| 5 | -0.20 | 0.41 | -0.28% | 0.62% | 4.9% |
| 10 | -0.13 | 0.37 | -0.20% | 0.52% | 4.1% |
| 20 | 0.03 | 0.46 | 0.05% | 0.47% | 3.7% |
| 40 | 0.13 | 0.50 | 0.25% | 0.43% | 3.4% |
| 60 | 0.15 | 0.49 | 0.29% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.32 | 0.32 | 0.31 | 0.32 | 0.33 | 0.32 | 0.32 | 0.31 | 0.30 | 0.31 | 0.30 | 0.29 | 0.27 | 0.27 | 0.27 | 0.27 | 0.29 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.59 | 0.45 | 1.59 | 0.45 | 2.88 | 2.47 |
| 2013 | 0.55 | 1.92 | 0.66 | 1.92 | 0.66 | 0.90 | 0.37 |
| 2014 | 0.26 | 0.89 | -0.34 | 0.89 | -0.34 | 1.86 | 1.40 |
| 2015 | 0.63 | 1.91 | 0.88 | 1.91 | 0.88 | 1.08 | 0.74 |
| 2016 | 0.29 | -0.02 | -1.16 | -0.02 | -1.16 | -0.39 | -0.76 |
| 2017 | 0.12 | 0.83 | -0.19 | 0.83 | -0.19 | 0.96 | 0.55 |
| 2018 | 0.37 | 0.55 | -0.53 | 0.55 | -0.53 | -1.44 | -1.88 |
| 2019 | 0.36 | 0.72 | -0.27 | 0.72 | -0.27 | -0.31 | -0.67 |
| 2020 | 0.30 | 0.29 | -0.33 | 0.29 | -0.33 | -0.51 | -0.73 |
| 2021 | 0.46 | 0.27 | -0.57 | 0.27 | -0.57 | 1.33 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: -45% of the gross P&L (12% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 0.95% against 1.04%).
- Against the market: long side 0.91% a year (Sharpe 0.83), short side 0.14% (Sharpe 0.13; positive = its names lagged the market); long share 87%. Raw: long 8.77%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 0.63% | 0.82 | 0.34 |
| mid | 29% | 0.31% | 0.39 | 0.33 |
| high | 10% | 0.10% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRO@2004-01-02 | MRO | 0.044% | 4.2% | 2293 |
| BLNK@2018-02-14 | BLNK | -0.043% | -4.1% | 295 |
| CWEI@2004-01-02 |  | 0.042% | 4.1% | 1168 |
| UNXLD@2010-12-10 | UNXL | -0.038% | -3.7% | 392 |
| ONCE@2015-01-30 |  | -0.037% | -3.6% | 900 |
| PTCT@2013-06-20 | PTCT | -0.036% | -3.5% | 1631 |
| NBR@2004-01-02 | NBR | -0.036% | -3.4% | 1842 |
| ATRO@2004-01-02 | ATRO | -0.035% | -3.3% | 1749 |
| CCXI@2012-02-08 | CCXI | -0.033% | -3.2% | 420 |
| NVAX@2004-01-02 | NVAX | -0.033% | -3.2% | 882 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00113 | 230.9% | 0.2613% | 2.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00138 | 170.8% | 0.2360% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00135 | 151.2% | 0.2034% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00113 | 168.1% | -0.1897% | -1.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00135 | 140.1% | 0.1887% | 1.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00189 | 98.0% | 0.1848% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00147 | 120.1% | -0.1762% | -1.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00141 | 112.2% | 0.1585% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00117 | 134.8% | -0.1583% | -1.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00162 | 97.6% | 0.1582% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.42 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **12,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
