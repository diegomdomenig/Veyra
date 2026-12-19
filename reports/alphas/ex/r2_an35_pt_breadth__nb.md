# r2_an35_pt_breadth__nb

As main with the denominator NB + 2 (NB: distinct named brokers with any item on the company over the last 252 sessions).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -57% / 16% / 27% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0086 / 4.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.37 |
| residual Sharpe after momentum and reversal | 0.34 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.41 |
| rank IC x 100 | 0.26 | 0.40 |
| IC t-stat | 2.70 | 3.45 |
| P&L t-stat, gross, unsmoothed | 1.53 | 1.16 |
| Sharpe, gross, best-net half-life | 0.51 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.34** | 0.66 | 0.02 | 0.79 |
| unsmoothed (h0) | 0.48 | 0.40 | 0.46 | -0.07 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.14 | 0.17 | 0.04 | -0.03 | -0.03 | 0.83 | -0.04 | 0.36 | 0.20 | -0.37 | -0.33 | -0.29 | -0.26 | 0.28 | 0.77 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.48 | -0.23% | 1.35% | 10.7% |
| 2 | -0.01 | 0.41 | -0.02% | 0.96% | 7.6% |
| 5 | 0.02 | 0.37 | 0.05% | 0.79% | 6.2% |
| 10 | 0.06 | 0.36 | 0.16% | 0.66% | 5.2% |
| 20 | 0.14 | 0.39 | 0.44% | 0.53% | 4.2% |
| 40 | 0.25 | 0.46 | 0.83% | 0.43% | 3.4% |
| 60 | 0.32 | 0.51 | 1.07% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.29 | 0.29 | 0.28 | 0.30 | 0.27 | 0.26 | 0.25 | 0.26 | 0.25 | 0.24 | 0.27 | 0.28 | 0.31 | 0.32 | 0.33 | 0.32 | 0.31 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.15 | -0.07 | -0.34 | -1.01 | 0.15 | -0.07 |
| 2013 | 0.62 | 1.52 | 1.25 | 1.81 | 1.00 | 1.52 | 1.25 |
| 2014 | 0.04 | 0.83 | 0.48 | 1.48 | 0.64 | 0.83 | 0.48 |
| 2015 | 0.36 | 0.89 | 0.66 | 1.42 | 0.79 | 0.89 | 0.66 |
| 2016 | -0.22 | -1.26 | -1.55 | -1.54 | -2.25 | -1.26 | -1.55 |
| 2017 | -0.24 | 0.71 | 0.48 | 1.09 | 0.56 | 0.71 | 0.48 |
| 2018 | 0.48 | 0.89 | 0.70 | 0.83 | 0.22 | 0.89 | 0.70 |
| 2019 | 0.13 | -0.73 | -0.90 | -0.56 | -1.10 | -0.73 | -0.90 |
| 2020 | 0.55 | 0.57 | 0.45 | 0.20 | -0.16 | 0.57 | 0.45 |
| 2021 | 0.86 | 1.65 | 1.49 | 1.00 | 0.50 | 1.65 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -57% of the gross P&L (16% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.57% against 1.70%).
- Against the market: long side 1.17% a year (Sharpe 0.53), short side 0.53% (Sharpe 0.34; positive = its names lagged the market); long share 69%. Raw: long 9.04%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.12% | 0.14 | 0.23 |
| mid | 48% | 0.81% | 0.60 | 0.34 |
| high | 45% | 0.76% | 0.37 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.087% | 5.1% | 40 |
| RXDX@2014-03-14 |  | 0.077% | 4.5% | 81 |
| ESPR@2013-06-26 | ESPR | 0.063% | 3.7% | 1762 |
| ZYNE@2015-08-05 | ZYNE | -0.063% | -3.7% | 632 |
| RNG@2013-09-27 | RNG | 0.057% | 3.3% | 1616 |
| MARA@2014-07-28 | MARA | 0.051% | 3.0% | 251 |
| NFLX@2004-01-02 | NFLX | 0.051% | 3.0% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.049% | 2.9% | 1407 |
| NVAX@2004-01-02 | NVAX | 0.048% | 2.8% | 985 |
| NVDA@2004-01-02 | NVDA | 0.045% | 2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00594 | 140.1% | 0.8326% | 4.9% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00956 | 72.7% | 0.6948% | 4.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00262 | 145.0% | 0.3793% | 2.2% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00418 | 78.6% | -0.3287% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00283 | 87.7% | -0.2481% | -1.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00309 | 71.9% | -0.2226% | -1.3% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.00588 | 37.0% | 0.2174% | 1.3% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00247 | 85.8% | -0.2119% | -1.2% |  |
| 2017-12-11 | OSTK@2004-01-02 | OSTK | 0.00960 | 22.0% | 0.2114% | 1.2% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00415 | 50.0% | -0.2079% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -14% of the gross P&L (15% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.26% against 1.37%).
- Against the market: long side 1.28% a year (Sharpe 0.65), short side 0.08% (Sharpe 0.05; positive = its names lagged the market); long share 94%. Raw: long 9.16%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.28% | 0.30 | 0.19 |
| mid | 33% | 0.46% | 0.34 | 0.33 |
| high | 46% | 0.63% | 0.34 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.092% | -6.7% | 481 |
| NFLX@2004-01-02 | NFLX | 0.079% | 5.8% | 2505 |
| NVDA@2004-01-02 | NVDA | 0.066% | 4.8% | 2493 |
| KITE@2014-06-20 |  | 0.063% | 4.6% | 543 |
| INHX@2004-06-04 |  | 0.062% | 4.5% | 40 |
| BCRX@2004-01-02 | BCRX | -0.062% | -4.5% | 700 |
| FL@2004-01-02 | FL | 0.059% | 4.3% | 2290 |
| FRED@2004-01-02 | FRED | 0.059% | 4.3% | 662 |
| NLNK@2011-11-11 | NLNK | -0.058% | -4.2% | 429 |
| ALGN@2004-01-02 | ALGN | 0.057% | 4.1% | 1938 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.01445 | 52.5% | -0.7589% | -5.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00424 | 140.1% | 0.5948% | 4.4% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.01473 | -34.1% | -0.5018% | -3.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01213 | -35.5% | 0.4306% | 3.2% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.01344 | 28.0% | 0.3764% | 2.8% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.01292 | -27.9% | 0.3609% | 2.6% |  |
| 2017-08-04 | CARA@2014-01-31 | CARA | -0.01508 | 22.9% | -0.3448% | -2.5% |  |
| 2017-08-03 | SEDG@2015-03-26 | SEDG | 0.01533 | 20.8% | 0.3186% | 2.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00364 | -87.3% | 0.3177% | 2.3% | yes |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00519 | -60.6% | 0.3147% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.29 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **92,493**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
