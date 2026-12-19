# r2_an35_pt_breadth__w63

As main over the last 63 sessions.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 16% / 23% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 44% |
| event IC (scored names only), mean / t-stat | 0.0083 / 4.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.38% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.45 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.28 |
| residual Sharpe after momentum and reversal | 0.55 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.47 |
| rank IC x 100 | 0.39 | 0.57 |
| IC t-stat | 3.41 | 4.30 |
| P&L t-stat, gross, unsmoothed | 1.40 | 0.88 |
| Sharpe, gross, best-net half-life | 0.59 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.55** | 0.66 | 0.01 | 0.81 |
| unsmoothed (h0) | 0.44 | 0.31 | 0.50 | -0.05 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.16 | 0.04 | -0.03 | -0.03 | 0.84 | -0.04 | 0.37 | 0.19 | -0.39 | -0.33 | -0.29 | -0.26 | 0.28 | 0.78 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.44 | 0.08% | 0.90% | 7.2% |
| 2 | 0.07 | 0.40 | 0.21% | 0.68% | 5.4% |
| 5 | 0.12 | 0.41 | 0.35% | 0.58% | 4.6% |
| 10 | 0.17 | 0.42 | 0.50% | 0.51% | 4.1% |
| 20 | 0.25 | 0.47 | 0.75% | 0.44% | 3.5% |
| 40 | 0.35 | 0.55 | 1.14% | 0.38% | 3.0% |
| 60 | 0.41 | 0.59 | 1.38% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.37 | 0.36 | 0.36 | 0.37 | 0.37 | 0.37 | 0.37 | 0.36 | 0.36 | 0.36 | 0.36 | 0.37 | 0.37 | 0.39 | 0.39 | 0.39 | 0.38 | 0.38 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.24 | 0.03 | 0.17 | -0.33 | 0.24 | 0.03 |
| 2013 | 0.91 | 1.47 | 1.20 | 2.18 | 1.59 | 1.47 | 1.20 |
| 2014 | 0.20 | 0.95 | 0.62 | 1.13 | 0.50 | 0.95 | 0.62 |
| 2015 | 0.35 | 1.02 | 0.80 | 1.10 | 0.59 | 1.02 | 0.80 |
| 2016 | -0.02 | -0.56 | -0.83 | -1.24 | -1.81 | -0.56 | -0.83 |
| 2017 | -0.51 | 0.59 | 0.35 | 0.36 | -0.10 | 0.59 | 0.35 |
| 2018 | 0.52 | 1.04 | 0.85 | 0.94 | 0.54 | 1.04 | 0.85 |
| 2019 | 0.11 | -0.69 | -0.86 | -0.83 | -1.21 | -0.69 | -0.86 |
| 2020 | 0.83 | 0.66 | 0.54 | 0.34 | 0.08 | 0.66 | 0.54 |
| 2021 | 1.21 | 1.67 | 1.51 | 0.99 | 0.65 | 1.67 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -39% of the gross P&L (16% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.87% against 1.98%).
- Against the market: long side 1.30% a year (Sharpe 0.60), short side 0.69% (Sharpe 0.41; positive = its names lagged the market); long share 65%. Raw: long 9.16%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.24% | 0.33 | 0.19 |
| mid | 38% | 0.75% | 0.62 | 0.32 |
| high | 50% | 0.99% | 0.43 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.069% | 3.5% | 1279 |
| INHX@2004-06-04 |  | 0.061% | 3.1% | 40 |
| AMD@2004-01-02 | AMD | 0.060% | 3.0% | 1532 |
| SHOP@2015-05-21 | SHOP | 0.057% | 2.9% | 1407 |
| NFLX@2004-01-02 | NFLX | 0.056% | 2.8% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.055% | 2.8% | 1762 |
| RNG@2013-09-27 | RNG | 0.050% | 2.5% | 1616 |
| AMZN@2004-01-02 | AMZN | 0.049% | 2.5% | 2517 |
| ZYNE@2015-08-05 | ZYNE | -0.048% | -2.4% | 632 |
| NVDA@2004-01-02 | NVDA | 0.046% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00414 | 140.1% | 0.5801% | 2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00241 | 145.0% | 0.3492% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00172 | 199.7% | 0.3433% | 1.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00471 | 72.7% | 0.3423% | 1.7% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00345 | 71.9% | -0.2485% | -1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00277 | 87.7% | -0.2434% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00137 | 171.6% | -0.2352% | -1.2% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.00324 | -57.0% | 0.1849% | 0.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00196 | 87.3% | 0.1712% | 0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00173 | 97.6% | -0.1691% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -51% of the gross P&L (14% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.14% against 1.23%).
- Against the market: long side 0.90% a year (Sharpe 0.48), short side 0.34% (Sharpe 0.20; positive = its names lagged the market); long share 73%. Raw: long 8.77%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.14% | 0.20 | 0.17 |
| mid | 26% | 0.32% | 0.28 | 0.31 |
| high | 63% | 0.78% | 0.38 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.071% | 5.8% | 2517 |
| ZYNE@2015-08-05 | ZYNE | -0.069% | -5.6% | 571 |
| NVDA@2004-01-02 | NVDA | 0.065% | 5.3% | 2517 |
| AMD@2004-01-02 | AMD | 0.057% | 4.7% | 1532 |
| MNK@2013-07-01 | MNK | 0.054% | 4.3% | 1180 |
| FSLR@2006-11-17 | FSLR | 0.053% | 4.3% | 2424 |
| VSI@2009-10-28 | VSI | 0.051% | 4.1% | 1298 |
| FL@2004-01-02 | FL | 0.051% | 4.1% | 2418 |
| BRKS@2004-01-02 | AZTA | 0.047% | 3.8% | 1700 |
| SQ@2015-11-19 | SQ | 0.046% | 3.7% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00884 | 52.5% | -0.4642% | -3.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00254 | 140.1% | 0.3554% | 2.9% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.00994 | -34.1% | -0.3387% | -2.7% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.00908 | -36.5% | 0.3309% | 2.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00831 | -35.5% | 0.2950% | 2.4% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.00981 | 28.0% | 0.2746% | 2.2% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.00890 | -27.9% | 0.2486% | 2.0% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01010 | 22.9% | -0.2308% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00108 | 199.7% | 0.2167% | 1.8% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.01050 | -20.4% | -0.2138% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.38 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **92,465**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
