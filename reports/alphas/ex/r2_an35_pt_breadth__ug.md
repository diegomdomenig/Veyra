# r2_an35_pt_breadth__ug

As main with every other universe name of a live session at 0 (ungated: 0 if none).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 15% / 27% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 67% |
| event IC (scored names only), mean / t-stat | 0.0095 / 4.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.68% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.35 |
| residual Sharpe after momentum and reversal | 0.44 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.42 |
| rank IC x 100 | 0.15 | 0.40 |
| IC t-stat | 1.34 | 3.34 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.09 |
| Sharpe, gross, best-net half-life | 0.54 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.44** | 0.64 | 0.00 | 0.80 |
| unsmoothed (h0) | 0.48 | 0.43 | 0.42 | -0.08 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | 0.14 | 0.04 | -0.02 | -0.05 | 0.83 | -0.03 | 0.36 | 0.20 | -0.39 | -0.33 | -0.29 | -0.25 | 0.28 | 0.77 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.48 | -0.12% | 1.09% | 8.7% |
| 2 | -0.01 | 0.39 | -0.03% | 0.81% | 6.4% |
| 5 | 0.01 | 0.36 | 0.02% | 0.69% | 5.5% |
| 10 | 0.06 | 0.36 | 0.15% | 0.59% | 4.7% |
| 20 | 0.14 | 0.40 | 0.42% | 0.49% | 3.9% |
| 40 | 0.27 | 0.48 | 0.84% | 0.41% | 3.2% |
| 60 | 0.34 | 0.54 | 1.11% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.16 | 0.17 | 0.16 | 0.17 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.17 | 0.18 | 0.19 | 0.21 | 0.19 | 0.20 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.03 | -0.20 | -0.32 | -0.98 | 0.03 | -0.20 |
| 2013 | 0.65 | 1.54 | 1.25 | 2.05 | 1.29 | 1.54 | 1.25 |
| 2014 | -0.02 | 0.95 | 0.61 | 1.52 | 0.77 | 0.95 | 0.61 |
| 2015 | -0.11 | 1.16 | 0.93 | 1.44 | 0.80 | 1.16 | 0.93 |
| 2016 | -0.02 | -0.81 | -1.08 | -1.35 | -2.00 | -0.81 | -1.08 |
| 2017 | -0.50 | 0.55 | 0.30 | 1.23 | 0.74 | 0.55 | 0.30 |
| 2018 | 0.05 | 1.10 | 0.90 | 0.78 | 0.22 | 1.10 | 0.90 |
| 2019 | 0.01 | -0.50 | -0.67 | -0.58 | -1.10 | -0.50 | -0.67 |
| 2020 | 0.54 | 0.59 | 0.47 | 0.02 | -0.31 | 0.59 | 0.47 |
| 2021 | 0.73 | 1.28 | 1.11 | 0.93 | 0.45 | 1.28 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -57% of the gross P&L (15% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.66% against 1.73%).
- Against the market: long side 1.06% a year (Sharpe 0.51), short side 0.68% (Sharpe 0.42; positive = its names lagged the market); long share 61%. Raw: long 8.92%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.19% | 0.22 | 0.21 |
| mid | 23% | 0.39% | 0.34 | 0.31 |
| high | 66% | 1.14% | 0.47 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.069% | 4.0% | 40 |
| NVDA@2004-01-02 | NVDA | 0.064% | 3.7% | 2517 |
| SQ@2015-11-19 | SQ | 0.064% | 3.7% | 1279 |
| AMD@2004-01-02 | AMD | 0.062% | 3.6% | 1532 |
| ESPR@2013-06-26 | ESPR | 0.054% | 3.1% | 1762 |
| RNG@2013-09-27 | RNG | 0.054% | 3.1% | 1616 |
| SHOP@2015-05-21 | SHOP | 0.054% | 3.1% | 1407 |
| ZYNE@2015-08-05 | ZYNE | -0.049% | -2.8% | 632 |
| AMZN@2004-01-02 | AMZN | 0.048% | 2.8% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.046% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00466 | 140.1% | 0.6536% | 3.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00529 | 72.7% | 0.3841% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00170 | 145.0% | 0.2468% | 1.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00335 | 71.9% | -0.2408% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2060% | -1.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00261 | 78.6% | -0.2053% | -1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00180 | 97.6% | -0.1762% | -1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00187 | 87.7% | -0.1641% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00191 | 85.8% | -0.1636% | -0.9% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00440 | -35.5% | 0.1564% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -33% of the gross P&L (17% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.13% against 1.22%).
- Against the market: long side 1.00% a year (Sharpe 0.58), short side 0.21% (Sharpe 0.14; positive = its names lagged the market); long share 82%. Raw: long 8.87%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.10 | 0.19 |
| mid | 29% | 0.35% | 0.34 | 0.30 |
| high | 65% | 0.79% | 0.39 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.086% | 7.0% | 2517 |
| ZYNE@2015-08-05 | ZYNE | -0.075% | -6.1% | 632 |
| NFLX@2004-01-02 | NFLX | 0.074% | 6.0% | 2517 |
| KITE@2014-06-20 |  | 0.065% | 5.3% | 590 |
| AMD@2004-01-02 | AMD | 0.064% | 5.2% | 1532 |
| FSLR@2006-11-17 | FSLR | 0.054% | 4.4% | 2517 |
| FL@2004-01-02 | FL | 0.054% | 4.4% | 2517 |
| CWEI@2004-01-02 |  | -0.051% | -4.2% | 1340 |
| FRED@2004-01-02 | FRED | 0.050% | 4.1% | 1469 |
| SOLR@2008-07-24 |  | 0.048% | 3.9% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01169 | 52.5% | -0.6137% | -5.0% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01260 | -34.1% | -0.4292% | -3.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00298 | 140.1% | 0.4171% | 3.4% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01378 | 28.0% | 0.3859% | 3.2% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01167 | -27.9% | 0.3258% | 2.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00843 | -35.5% | 0.2994% | 2.4% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01277 | 22.9% | -0.2919% | -2.4% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01331 | 20.8% | 0.2767% | 2.3% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.01324 | -20.4% | -0.2698% | -2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00222 | 114.4% | -0.2538% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.22 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **92,633**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
