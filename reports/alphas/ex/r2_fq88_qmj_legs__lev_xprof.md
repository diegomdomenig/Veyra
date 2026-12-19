# r2_fq88_qmj_legs__lev_xprof

Leverage (-debt / assets) at equal PROF, rank residual.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 12% / -17% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 0.21% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.16 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.16 |
| residual Sharpe after momentum and reversal | 0.50 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.07 |
| rank IC x 100 | 0.16 | -0.10 |
| IC t-stat | 1.33 | -0.68 |
| P&L t-stat, gross, unsmoothed | 1.25 | 0.49 |
| Sharpe, gross, best-net half-life | 0.49 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | -0.00 |
| best-net half-life | 40 | 20 |
| style R² | 0.70 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.50** | 0.23 | -0.10 | 0.20 |
| unsmoothed (h0) | 0.44 | 0.43 | 0.26 | -0.09 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.14 | 0.30 | -0.04 | 0.05 | -0.02 | 0.40 | 0.14 | 0.40 | -0.06 | -0.33 | -0.44 | -0.45 | -0.71 | 0.26 | 0.70 | 1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.44 | 0.50% | 0.36% | 2.9% |
| 2 | 0.23 | 0.44 | 0.58% | 0.30% | 2.4% |
| 5 | 0.24 | 0.45 | 0.62% | 0.28% | 2.2% |
| 10 | 0.26 | 0.46 | 0.66% | 0.27% | 2.2% |
| 20 | 0.27 | 0.48 | 0.69% | 0.27% | 2.1% |
| 40 | 0.29 | 0.49 | 0.72% | 0.26% | 2.1% |
| 60 | 0.28 | 0.49 | 0.71% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.16 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.15 | 0.14 | 0.15 | 0.16 | 0.15 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | -1.47 | -1.82 | -1.57 | -1.97 | -1.50 | -1.85 |
| 2013 | -0.68 | -1.49 | -1.84 | -1.62 | -2.02 | -1.51 | -1.86 |
| 2014 | 0.28 | 1.76 | 1.51 | 2.15 | 1.88 | 1.85 | 1.60 |
| 2015 | 0.70 | 1.25 | 1.07 | 1.30 | 1.10 | 1.28 | 1.09 |
| 2016 | -0.43 | -1.51 | -1.70 | -1.58 | -1.79 | -1.47 | -1.66 |
| 2017 | 0.31 | 1.21 | 0.98 | 1.07 | 0.79 | 1.19 | 0.96 |
| 2018 | 1.18 | 2.66 | 2.43 | 2.56 | 2.26 | 2.65 | 2.42 |
| 2019 | -0.25 | -0.41 | -0.64 | -0.84 | -1.19 | -0.47 | -0.70 |
| 2020 | 0.80 | 1.75 | 1.60 | 1.62 | 1.46 | 1.74 | 1.59 |
| 2021 | 0.02 | -0.51 | -0.71 | -0.35 | -0.59 | -0.51 | -0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 27% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.13% against 1.22%).
- Against the market: long side 1.04% a year (Sharpe 0.53), short side 0.19% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 8.90%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.86% | 0.76 | 0.33 |
| mid | 5% | 0.06% | 0.04 | 0.34 |
| high | 25% | 0.30% | 0.34 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.068% | -5.6% | 2517 |
| STRP@2013-08-01 |  | 0.062% | 5.1% | 565 |
| PODD@2007-05-15 | PODD | -0.060% | -4.9% | 2477 |
| ALNY@2004-05-28 | ALNY | 0.057% | 4.7% | 2517 |
| GME@2004-01-02 | GME | -0.052% | -4.3% | 2285 |
| UBNT@2011-10-14 | UI | -0.049% | -4.0% | 2307 |
| TWP@2004-01-02 | TREX | 0.048% | 3.9% | 2471 |
| MXB@2007-11-15 | MSCI | -0.048% | -3.9% | 2517 |
| TDG@2006-03-15 | TDG | -0.047% | -3.8% | 2517 |
| MCO@2004-01-02 | MCO | -0.045% | -3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00090 | 281.1% | 0.2535% | 2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00083 | 295.4% | 0.2453% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00162 | 151.2% | 0.2446% | 2.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00198 | 97.6% | -0.1935% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00111 | 170.8% | 0.1895% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1612% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00153 | 95.2% | -0.1461% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00126 | 112.4% | -0.1412% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1400% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00100 | 134.8% | -0.1344% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 21% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.00% against 1.12%).
- Against the market: long side 0.91% a year (Sharpe 0.45), short side 0.22% (Sharpe 0.16; positive = its names lagged the market); long share 80%. Raw: long 8.77%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.72% | 0.64 | 0.32 |
| mid | 9% | 0.10% | 0.07 | 0.34 |
| high | 26% | 0.30% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.066% | -6.0% | 2517 |
| STRP@2013-08-01 |  | 0.064% | 5.7% | 565 |
| PODD@2007-05-15 | PODD | -0.057% | -5.1% | 2477 |
| ALNY@2004-05-28 | ALNY | 0.056% | 5.1% | 2517 |
| SOLR@2008-07-24 |  | 0.052% | 4.6% | 404 |
| UBNT@2011-10-14 | UI | -0.049% | -4.4% | 2307 |
| TWP@2004-01-02 | TREX | 0.049% | 4.4% | 2471 |
| HTI@2004-11-01 | HALO | -0.046% | -4.1% | 2468 |
| MXB@2007-11-15 | MSCI | -0.046% | -4.1% | 2517 |
| GME@2004-01-02 | GME | -0.044% | -4.0% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00095 | 281.1% | 0.2662% | 2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2530% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00157 | 151.2% | 0.2371% | 2.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00222 | -92.8% | 0.2058% | 1.8% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1855% | -1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00181 | 97.6% | -0.1763% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1689% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00104 | 146.0% | -0.1513% | -1.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00169 | 87.0% | 0.1469% | 1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00127 | 114.4% | -0.1448% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.26 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **87,215**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
