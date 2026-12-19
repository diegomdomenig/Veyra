# r2_fq88_qmj_legs__safe

SAFE leg alone: -debt / assets, -O-score (FQ35a), -earnings volatility (FQ24b) (variant b).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.55 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -99% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | -0.02 |
| residual Sharpe after momentum and reversal | 0.51 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.08 |
| rank IC x 100 | 0.40 | 0.54 |
| IC t-stat | 4.60 | 4.30 |
| P&L t-stat, gross, unsmoothed | 1.15 | -0.06 |
| Sharpe, gross, best-net half-life | 0.45 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.52 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.51** | 0.06 | -0.06 | 0.05 |
| unsmoothed (h0) | 0.45 | 0.51 | 0.06 | -0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.16 | -0.09 | -0.00 | 0.13 | -0.32 | 0.15 | 0.14 | 0.21 | 0.09 | -0.08 | -0.17 | 0.11 | -0.55 | -0.00 | 0.52 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.45 | 0.16% | 0.33% | 2.7% |
| 2 | 0.08 | 0.40 | 0.13% | 0.28% | 2.3% |
| 5 | 0.06 | 0.37 | 0.10% | 0.27% | 2.1% |
| 10 | 0.05 | 0.35 | 0.08% | 0.26% | 2.1% |
| 20 | 0.05 | 0.35 | 0.09% | 0.26% | 2.0% |
| 40 | 0.07 | 0.37 | 0.12% | 0.25% | 2.0% |
| 60 | 0.08 | 0.37 | 0.13% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.39 | 0.37 | 0.37 | 0.37 | 0.36 | 0.36 | 0.36 | 0.35 | 0.34 | 0.34 | 0.33 | 0.33 | 0.34 | 0.33 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -1.64 | -2.03 | -1.64 | -2.03 | -1.64 | -2.03 |
| 2013 | -0.40 | -2.30 | -2.71 | -2.30 | -2.71 | -2.30 | -2.71 |
| 2014 | 0.58 | 1.39 | 0.99 | 1.39 | 0.99 | 1.39 | 0.99 |
| 2015 | 0.60 | 1.76 | 1.39 | 1.76 | 1.39 | 1.76 | 1.39 |
| 2016 | 0.36 | 0.86 | 0.50 | 0.86 | 0.50 | 0.86 | 0.50 |
| 2017 | 0.26 | -0.28 | -0.70 | -0.28 | -0.70 | -0.28 | -0.70 |
| 2018 | 1.03 | 2.67 | 2.29 | 2.67 | 2.29 | 2.67 | 2.29 |
| 2019 | 0.04 | -0.75 | -1.13 | -0.75 | -1.13 | -0.75 | -1.13 |
| 2020 | 0.49 | 0.65 | 0.36 | 0.65 | 0.36 | 0.65 | 0.36 |
| 2021 | 0.85 | 1.43 | 1.12 | 1.43 | 1.12 | 1.43 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -99% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.89% against 0.74%).
- Against the market: long side 0.60% a year (Sharpe 0.47), short side 0.13% (Sharpe 0.11; positive = its names lagged the market); long share 82%. Raw: long 8.47%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | 1.33% | 1.23 | 0.33 |
| mid | -24% | -0.18% | -0.16 | 0.33 |
| high | -55% | -0.41% | -0.55 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RGEN@2004-01-02 | RGEN | 0.052% | 7.0% | 1911 |
| PODD@2007-05-15 | PODD | -0.048% | -6.5% | 2477 |
| NTLA@2016-05-06 | NTLA | 0.046% | 6.2% | 1048 |
| TTD@2016-09-21 | TTD | 0.046% | 6.2% | 1070 |
| MPWR@2004-11-19 | MPWR | 0.046% | 6.1% | 2468 |
| AMBA@2012-10-10 | AMBA | 0.045% | 6.1% | 2078 |
| MED@2004-01-02 | MED | 0.045% | 6.0% | 2465 |
| GME@2004-01-02 | GME | -0.045% | -6.0% | 2285 |
| MCO@2004-01-02 | MCO | -0.043% | -5.8% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.043% | -5.8% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00171 | 121.7% | 0.2078% | 2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00115 | 168.1% | -0.1936% | -2.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00087 | 199.7% | -0.1743% | -2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1600% | -2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00144 | 97.6% | -0.1402% | -1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00146 | -92.8% | 0.1356% | 1.8% | yes |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00117 | 114.4% | -0.1341% | -1.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00149 | 81.4% | -0.1216% | -1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00087 | 134.8% | -0.1170% | -1.6% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00187 | -62.3% | 0.1164% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.42 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **85,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
