# r2_fc1_growth_accel_sur__raw_xbase

Unscaled revenue acceleration minus its cross-sectional fit on last quarter's growth G4(rev)[1] (the two improvements together).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -116% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.83 |
| IC t-stat (Newey-West, 10 lags) | 5.52 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 5.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.44 |
| residual Sharpe after momentum and reversal | 0.32 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.45 |
| rank IC x 100 | 0.69 | 0.68 |
| IC t-stat | 5.52 | 4.93 |
| P&L t-stat, gross, unsmoothed | 1.59 | 1.40 |
| Sharpe, gross, best-net half-life | 0.47 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.16 |
| best-net half-life | 40 | 20 |
| style R² | 0.75 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.32** | 0.41 | 0.02 | 0.57 |
| unsmoothed (h0) | 0.52 | 0.32 | 0.41 | 0.02 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.13 | 0.21 | 0.04 | -0.04 | 0.10 | 0.69 | -0.06 | 0.48 | 0.09 | -0.43 | -0.41 | -0.33 | -0.31 | 0.58 | 0.75 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.52 | 0.03% | 0.99% | 7.9% |
| 2 | 0.10 | 0.46 | 0.27% | 0.66% | 5.2% |
| 5 | 0.14 | 0.43 | 0.36% | 0.53% | 4.2% |
| 10 | 0.21 | 0.46 | 0.57% | 0.43% | 3.4% |
| 20 | 0.25 | 0.47 | 0.72% | 0.39% | 3.1% |
| 40 | 0.27 | 0.47 | 0.83% | 0.36% | 2.8% |
| 60 | 0.24 | 0.43 | 0.78% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.69 | 0.70 | 0.71 | 0.71 | 0.72 | 0.70 | 0.70 | 0.68 | 0.67 | 0.69 | 0.69 | 0.68 | 0.65 | 0.64 | 0.64 | 0.64 | 0.65 | 0.66 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 0.70 | -0.07 | 0.70 | -0.07 | 1.05 | 0.73 |
| 2013 | 0.39 | 0.26 | -0.62 | 0.26 | -0.62 | 0.10 | -0.27 |
| 2014 | 0.47 | 1.20 | 0.35 | 1.20 | 0.35 | 1.49 | 1.15 |
| 2015 | 1.37 | 1.67 | 1.18 | 1.67 | 1.18 | 1.35 | 1.15 |
| 2016 | -0.06 | -1.68 | -2.19 | -1.68 | -2.19 | -1.72 | -1.92 |
| 2017 | 1.45 | 3.08 | 2.37 | 3.08 | 2.37 | 2.52 | 2.28 |
| 2018 | 0.69 | 0.41 | -0.29 | 0.41 | -0.29 | -0.12 | -0.39 |
| 2019 | 0.61 | 0.12 | -0.43 | 0.12 | -0.43 | -0.21 | -0.44 |
| 2020 | 0.91 | 0.32 | 0.04 | 0.32 | 0.04 | 0.65 | 0.53 |
| 2021 | 0.83 | 0.63 | 0.13 | 0.63 | 0.13 | 0.52 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -116% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.33% against 1.28%).
- Against the market: long side 1.09% a year (Sharpe 0.65), short side 0.18% (Sharpe 0.13; positive = its names lagged the market); long share 86%. Raw: long 8.97%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.29% | 0.29 | 0.33 |
| mid | 50% | 0.64% | 0.60 | 0.34 |
| high | 27% | 0.35% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.080% | -6.3% | 2017 |
| MGNX@2013-10-10 | MGNX | 0.054% | 4.2% | 1568 |
| ONCE@2015-01-30 |  | -0.048% | -3.8% | 900 |
| TSLA@2010-06-29 | TSLA | 0.045% | 3.5% | 2373 |
| ARNA@2004-01-02 | ARNA | -0.044% | -3.4% | 1463 |
| SGEN@2004-01-02 | SGEN | 0.042% | 3.3% | 2332 |
| GEB@2004-01-02 | INO | -0.040% | -3.1% | 1157 |
| UNXLD@2010-12-10 | UNXL | -0.037% | -2.9% | 392 |
| SRNE@2013-10-25 | SRNE | 0.037% | 2.9% | 800 |
| ITMN@2004-01-02 |  | 0.037% | 2.9% | 624 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00134 | 230.9% | 0.3088% | 2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00216 | 130.4% | 0.2823% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00174 | 134.8% | -0.2348% | -1.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00130 | 170.8% | 0.2214% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00203 | 103.9% | -0.2107% | -1.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00171 | 120.1% | -0.2054% | -1.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00198 | 98.0% | 0.1939% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00102 | 168.1% | -0.1716% | -1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00184 | -92.8% | 0.1710% | 1.3% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00125 | 130.0% | 0.1630% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.66 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **11,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
