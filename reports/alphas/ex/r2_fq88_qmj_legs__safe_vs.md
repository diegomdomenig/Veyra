# r2_fq88_qmj_legs__safe_vs

SAFE leg sized by inverse volatility.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -105% / 11% / -22% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | -0.04 |
| residual Sharpe after momentum and reversal | 0.45 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.04 |
| rank IC x 100 | 0.40 | 0.54 |
| IC t-stat | 4.60 | 4.30 |
| P&L t-stat, gross, unsmoothed | 0.94 | -0.10 |
| Sharpe, gross, best-net half-life | 0.31 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.29 |
| best-net half-life | 60 | 0 |
| style R² | 0.47 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.45** | 0.05 | -0.06 | 0.05 |
| unsmoothed (h0) | 0.37 | 0.45 | 0.05 | -0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.14 | -0.03 | -0.05 | 0.14 | -0.32 | 0.09 | 0.21 | 0.17 | 0.03 | -0.08 | -0.17 | 0.01 | -0.54 | -0.05 | 0.47 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.37 | -0.09% | 0.37% | 3.0% |
| 2 | -0.07 | 0.33 | -0.11% | 0.34% | 2.7% |
| 5 | -0.08 | 0.31 | -0.12% | 0.33% | 2.6% |
| 10 | -0.09 | 0.30 | -0.13% | 0.32% | 2.5% |
| 20 | -0.08 | 0.30 | -0.12% | 0.31% | 2.5% |
| 40 | -0.06 | 0.31 | -0.09% | 0.31% | 2.4% |
| 60 | -0.06 | 0.31 | -0.09% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.39 | 0.37 | 0.37 | 0.37 | 0.36 | 0.36 | 0.36 | 0.35 | 0.34 | 0.34 | 0.33 | 0.33 | 0.34 | 0.33 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -1.91 | -2.40 | -1.91 | -2.40 | -2.13 | -2.56 |
| 2013 | -0.40 | -2.54 | -3.06 | -2.54 | -3.06 | -2.75 | -3.22 |
| 2014 | 0.58 | 0.72 | 0.23 | 0.72 | 0.23 | 0.53 | 0.10 |
| 2015 | 0.60 | 0.95 | 0.47 | 0.95 | 0.47 | 0.68 | 0.25 |
| 2016 | 0.36 | 1.31 | 0.86 | 1.31 | 0.86 | 1.00 | 0.59 |
| 2017 | 0.26 | 0.06 | -0.46 | 0.06 | -0.46 | -0.25 | -0.74 |
| 2018 | 1.03 | 2.39 | 1.93 | 2.39 | 1.93 | 2.40 | 1.98 |
| 2019 | 0.04 | -1.00 | -1.48 | -1.00 | -1.48 | -0.99 | -1.42 |
| 2020 | 0.49 | 0.85 | 0.54 | 0.85 | 0.54 | 1.28 | 1.04 |
| 2021 | 0.85 | 1.66 | 1.28 | 1.66 | 1.28 | 1.58 | 1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: -105% of the gross P&L (11% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.62% against 0.53%).
- Against the market: long side 0.55% a year (Sharpe 0.33), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 8.42%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 247% | 1.32% | 1.27 | 0.30 |
| mid | -61% | -0.32% | -0.33 | 0.33 |
| high | -86% | -0.46% | -0.68 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | -0.057% | -10.6% | 2477 |
| MOT@2004-01-02 | MSI | -0.056% | -10.6% | 2517 |
| MCO@2004-01-02 | MCO | -0.051% | -9.6% | 2517 |
| EXPO@2004-01-02 | EXPO | 0.046% | 8.6% | 2357 |
| RGEN@2004-01-02 | RGEN | 0.044% | 8.3% | 1911 |
| UPS@2004-01-02 | UPS | -0.044% | -8.3% | 2517 |
| PODD@2007-05-15 | PODD | -0.042% | -8.0% | 2477 |
| MPWR@2004-11-19 | MPWR | 0.042% | 7.9% | 2468 |
| NEOG@2004-01-02 | NEOG | 0.041% | 7.8% | 2371 |
| TDG@2006-03-15 | TDG | -0.041% | -7.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00081 | 171.6% | -0.1395% | -2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00083 | 121.7% | 0.1004% | 1.9% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00156 | 62.9% | 0.0984% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00068 | 130.0% | -0.0882% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00073 | 114.4% | -0.0840% | -1.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00102 | 81.4% | -0.0832% | -1.6% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00162 | -48.4% | 0.0786% | 1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00033 | 230.9% | -0.0767% | -1.4% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | -0.00210 | 35.6% | -0.0748% | -1.4% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00107 | 69.6% | -0.0742% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.42 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **86,977**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
