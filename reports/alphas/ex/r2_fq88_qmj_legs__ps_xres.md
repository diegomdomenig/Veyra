# r2_fq88_qmj_legs__ps_xres

PROF + SAFE without pre-revenue research firms (FQC16).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.98 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -53% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.31 |
| IC t-stat (Newey-West, 10 lags) | 6.48 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 6.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.57% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.17 |
| residual Sharpe after momentum and reversal | 0.95 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.98 | 0.23 |
| rank IC x 100 | 0.72 | 0.89 |
| IC t-stat | 6.48 | 4.94 |
| P&L t-stat, gross, unsmoothed | 2.34 | 0.46 |
| Sharpe, gross, best-net half-life | 0.91 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.48 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.95** | 0.14 | -0.07 | 0.12 |
| unsmoothed (h0) | 0.91 | 0.95 | 0.14 | -0.07 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.23 | -0.12 | 0.02 | 0.09 | -0.24 | 0.26 | 0.13 | 0.22 | 0.15 | -0.14 | -0.30 | 0.13 | -0.50 | 0.07 | 0.48 | 0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.60 | 0.91 | 1.15% | 0.36% | 2.8% |
| 2 | 0.53 | 0.82 | 1.02% | 0.30% | 2.4% |
| 5 | 0.49 | 0.77 | 0.95% | 0.28% | 2.2% |
| 10 | 0.47 | 0.74 | 0.91% | 0.27% | 2.1% |
| 20 | 0.47 | 0.74 | 0.91% | 0.26% | 2.1% |
| 40 | 0.48 | 0.74 | 0.92% | 0.25% | 2.0% |
| 60 | 0.48 | 0.74 | 0.92% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.69 | 0.66 | 0.66 | 0.65 | 0.64 | 0.64 | 0.63 | 0.62 | 0.61 | 0.60 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.59 | 0.58 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | -0.88 | -1.23 | -0.88 | -1.23 | -0.88 | -1.23 |
| 2013 | -0.03 | -1.47 | -1.87 | -1.47 | -1.87 | -1.47 | -1.87 |
| 2014 | 0.86 | 1.08 | 0.69 | 1.08 | 0.69 | 1.08 | 0.69 |
| 2015 | 1.09 | 2.42 | 2.09 | 2.42 | 2.09 | 2.42 | 2.09 |
| 2016 | 0.55 | 1.18 | 0.85 | 1.18 | 0.85 | 1.18 | 0.85 |
| 2017 | 0.84 | 0.67 | 0.28 | 0.67 | 0.28 | 0.67 | 0.28 |
| 2018 | 1.51 | 2.88 | 2.57 | 2.88 | 2.57 | 2.88 | 2.57 |
| 2019 | 0.01 | -0.81 | -1.16 | -0.81 | -1.16 | -0.81 | -1.16 |
| 2020 | 0.34 | 0.49 | 0.22 | 0.49 | 0.22 | 0.49 | 0.22 |
| 2021 | 1.66 | 2.61 | 2.34 | 2.61 | 2.34 | 2.61 | 2.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: -53% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 1.85% against 1.75%).
- Against the market: long side 1.17% a year (Sharpe 0.80), short side 0.57% (Sharpe 0.46; positive = its names lagged the market); long share 67%. Raw: long 9.05%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.37% | 1.42 | 0.32 |
| mid | 25% | 0.43% | 0.44 | 0.34 |
| high | -3% | -0.05% | -0.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.073% | 4.2% | 2465 |
| GME@2004-01-02 | GME | -0.062% | -3.6% | 2285 |
| MPWR@2004-11-19 | MPWR | 0.054% | 3.1% | 2468 |
| ALGN@2004-01-02 | ALGN | 0.052% | 3.0% | 2517 |
| TWP@2004-01-02 | TREX | 0.052% | 3.0% | 2471 |
| TSLA@2010-06-29 | TSLA | -0.052% | -3.0% | 2176 |
| EDMC@2009-10-02 | EDMC | 0.050% | 2.8% | 147 |
| MANH@2004-01-02 | MANH | 0.048% | 2.7% | 2480 |
| USNA@2004-01-02 | USNA | 0.048% | 2.7% | 2466 |
| PODD@2007-05-15 | PODD | -0.047% | -2.7% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00158 | 103.9% | -0.1646% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00115 | 134.8% | -0.1547% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00132 | 114.4% | -0.1504% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00098 | 145.0% | -0.1424% | -0.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00186 | 76.6% | 0.1422% | 0.8% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00212 | -62.3% | 0.1318% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00090 | 146.0% | 0.1315% | 0.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00157 | 81.4% | -0.1281% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00130 | 95.2% | -0.1239% | -0.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00175 | 68.6% | -0.1200% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.92 | 0.71 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **87,173**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
