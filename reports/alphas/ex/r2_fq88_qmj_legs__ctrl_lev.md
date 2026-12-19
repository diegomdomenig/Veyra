# r2_fq88_qmj_legs__ctrl_lev

Control (SAFE component): -(lt_debt + debt_current) / assets.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.46 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / -19% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 26% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 0.20% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.18 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.18 |
| residual Sharpe after momentum and reversal | 0.49 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.10 |
| rank IC x 100 | 0.22 | -0.05 |
| IC t-stat | 1.80 | -0.34 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.55 |
| Sharpe, gross, best-net half-life | 0.48 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.01 |
| best-net half-life | 40 | 0 |
| style R² | 0.71 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.49** | 0.23 | -0.10 | 0.21 |
| unsmoothed (h0) | 0.45 | 0.45 | 0.26 | -0.10 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.15 | 0.30 | -0.03 | 0.04 | -0.01 | 0.40 | 0.14 | 0.41 | -0.06 | -0.34 | -0.45 | -0.43 | -0.72 | 0.27 | 0.71 | 1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.45 | 0.58% | 0.32% | 2.5% |
| 2 | 0.24 | 0.45 | 0.60% | 0.28% | 2.3% |
| 5 | 0.25 | 0.45 | 0.62% | 0.27% | 2.2% |
| 10 | 0.25 | 0.46 | 0.64% | 0.27% | 2.1% |
| 20 | 0.27 | 0.47 | 0.67% | 0.26% | 2.1% |
| 40 | 0.28 | 0.48 | 0.69% | 0.26% | 2.1% |
| 60 | 0.28 | 0.48 | 0.68% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.21 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.18 | 0.19 | 0.19 | 0.19 | 0.18 | 0.19 | 0.20 | 0.20 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -1.52 | -1.85 | -1.49 | -1.86 | -1.53 | -1.87 |
| 2013 | -0.59 | -1.60 | -1.95 | -1.71 | -2.10 | -1.63 | -1.98 |
| 2014 | 0.40 | 1.77 | 1.51 | 2.21 | 1.93 | 1.86 | 1.60 |
| 2015 | 0.82 | 1.37 | 1.18 | 1.43 | 1.23 | 1.39 | 1.20 |
| 2016 | -0.33 | -1.36 | -1.56 | -1.39 | -1.61 | -1.31 | -1.51 |
| 2017 | 0.40 | 1.20 | 0.95 | 1.09 | 0.81 | 1.17 | 0.93 |
| 2018 | 1.18 | 2.68 | 2.45 | 2.56 | 2.31 | 2.64 | 2.41 |
| 2019 | -0.23 | -0.41 | -0.65 | -0.75 | -1.00 | -0.48 | -0.71 |
| 2020 | 0.83 | 1.74 | 1.60 | 1.63 | 1.48 | 1.73 | 1.59 |
| 2021 | -0.08 | -0.68 | -0.88 | -0.61 | -0.82 | -0.68 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.12% against 1.19%).
- Against the market: long side 1.02% a year (Sharpe 0.53), short side 0.19% (Sharpe 0.14; positive = its names lagged the market); long share 85%. Raw: long 8.88%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.85% | 0.77 | 0.32 |
| mid | 3% | 0.03% | 0.02 | 0.34 |
| high | 27% | 0.32% | 0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.069% | -5.8% | 2517 |
| PODD@2007-05-15 | PODD | -0.061% | -5.1% | 2477 |
| STRP@2013-08-01 |  | 0.055% | 4.6% | 565 |
| GME@2004-01-02 | GME | -0.055% | -4.6% | 2285 |
| TWP@2004-01-02 | TREX | 0.051% | 4.3% | 2471 |
| MXB@2007-11-15 | MSCI | -0.048% | -4.0% | 2517 |
| TDG@2006-03-15 | TDG | -0.048% | -4.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.047% | -3.9% | 2478 |
| ALNY@2004-05-28 | ALNY | 0.046% | 3.8% | 2517 |
| URI@2004-01-02 | URI | -0.046% | -3.8% | 2491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00146 | 151.2% | 0.2214% | 1.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00213 | 97.6% | -0.2082% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00068 | 281.1% | 0.1918% | 1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1827% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00116 | 146.0% | -0.1697% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00054 | 295.4% | 0.1598% | 1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00159 | 95.2% | -0.1510% | -1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00086 | 170.8% | 0.1473% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00125 | 112.4% | -0.1408% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00103 | 134.8% | -0.1387% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.05% against 1.15%).
- Against the market: long side 0.95% a year (Sharpe 0.48), short side 0.22% (Sharpe 0.16; positive = its names lagged the market); long share 82%. Raw: long 8.81%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.75% | 0.69 | 0.32 |
| mid | 9% | 0.10% | 0.08 | 0.34 |
| high | 25% | 0.29% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.067% | -5.8% | 2517 |
| PODD@2007-05-15 | PODD | -0.058% | -5.0% | 2477 |
| STRP@2013-08-01 |  | 0.058% | 5.0% | 565 |
| TWP@2004-01-02 | TREX | 0.050% | 4.4% | 2471 |
| SOLR@2008-07-24 |  | 0.049% | 4.3% | 404 |
| MXB@2007-11-15 | MSCI | -0.047% | -4.1% | 2517 |
| GME@2004-01-02 | GME | -0.046% | -4.0% | 2285 |
| HTI@2004-11-01 | HALO | -0.045% | -4.0% | 2468 |
| ALNY@2004-05-28 | ALNY | 0.045% | 4.0% | 2517 |
| TDG@2006-03-15 | TDG | -0.045% | -3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00148 | 151.2% | 0.2233% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00227 | -92.8% | 0.2106% | 1.8% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00072 | 281.1% | 0.2038% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1920% | -1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00196 | 97.6% | -0.1910% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1749% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00057 | 295.4% | 0.1697% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00109 | 146.0% | -0.1590% | -1.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00156 | 95.2% | -0.1485% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1464% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.31 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **86,305**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
