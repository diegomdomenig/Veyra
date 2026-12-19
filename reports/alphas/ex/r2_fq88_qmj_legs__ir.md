# r2_fq88_qmj_legs__ir

The total with each component ranked within its 2-digit SIC (irank) instead of across the universe.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.98 |
| IC t-stat (Newey-West, 10 lags) | 5.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 5.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.59.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.04 |
| residual Sharpe after momentum and reversal | 0.79 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.16 |
| rank IC x 100 | 0.58 | 0.93 |
| IC t-stat | 5.41 | 4.64 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.11 |
| Sharpe, gross, best-net half-life | 0.60 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | -0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.46 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.79** | -0.10 | -0.05 | 0.06 |
| unsmoothed (h0) | 0.60 | 0.79 | -0.10 | -0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | -0.38 | 0.04 | 0.07 | -0.29 | -0.23 | 0.11 | -0.19 | 0.15 | 0.27 | 0.10 | 0.53 | -0.05 | -0.25 | 0.46 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.60 | 0.54% | 0.44% | 3.5% |
| 2 | 0.23 | 0.51 | 0.46% | 0.33% | 2.6% |
| 5 | 0.19 | 0.46 | 0.39% | 0.30% | 2.4% |
| 10 | 0.18 | 0.44 | 0.36% | 0.28% | 2.2% |
| 20 | 0.16 | 0.42 | 0.33% | 0.27% | 2.1% |
| 40 | 0.14 | 0.40 | 0.29% | 0.26% | 2.1% |
| 60 | 0.14 | 0.40 | 0.28% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.56 | 0.53 | 0.53 | 0.52 | 0.51 | 0.51 | 0.51 | 0.50 | 0.49 | 0.49 | 0.49 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | -1.20 | -1.66 | -1.20 | -1.66 | -1.20 | -1.66 |
| 2013 | 0.02 | -1.80 | -2.30 | -1.80 | -2.30 | -1.80 | -2.30 |
| 2014 | 0.87 | 0.70 | 0.28 | 0.70 | 0.28 | 0.70 | 0.28 |
| 2015 | 0.63 | 1.08 | 0.71 | 1.08 | 0.71 | 1.08 | 0.71 |
| 2016 | 0.90 | 2.76 | 2.40 | 2.76 | 2.40 | 2.76 | 2.40 |
| 2017 | 0.61 | -0.22 | -0.65 | -0.22 | -0.65 | -0.22 | -0.65 |
| 2018 | 1.00 | 1.97 | 1.59 | 1.97 | 1.59 | 1.97 | 1.59 |
| 2019 | -0.23 | -1.33 | -1.73 | -1.33 | -1.73 | -1.33 | -1.73 |
| 2020 | -0.09 | -0.47 | -0.72 | -0.47 | -0.72 | -0.47 | -0.72 |
| 2021 | 1.70 | 3.15 | 2.88 | 3.15 | 2.88 | 3.15 | 2.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: -60% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.43% against 1.22%).
- Against the market: long side 0.89% a year (Sharpe 0.73), short side 0.33% (Sharpe 0.22; positive = its names lagged the market); long share 73%. Raw: long 8.77%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 1.20% | 1.26 | 0.31 |
| mid | 1% | 0.02% | 0.02 | 0.34 |
| high | 0% | 0.01% | 0.01 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.084% | -6.9% | 2478 |
| MED@2004-01-02 | MED | 0.067% | 5.5% | 2465 |
| TWP@2004-01-02 | TREX | 0.060% | 4.9% | 2471 |
| AMBA@2012-10-10 | AMBA | 0.054% | 4.4% | 2078 |
| MANH@2004-01-02 | MANH | 0.051% | 4.2% | 2480 |
| NVDA@2004-01-02 | NVDA | 0.050% | 4.1% | 2517 |
| AVII@2004-01-02 | SRPT | -0.048% | -3.9% | 2327 |
| SWKS@2004-01-02 | SWKS | 0.047% | 3.9% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.046% | -3.8% | 2479 |
| HEES@2006-01-31 | HEES | 0.046% | 3.8% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2712% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00092 | 230.9% | -0.2123% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00119 | 171.6% | -0.2037% | -1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00101 | 199.7% | -0.2015% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1898% | -1.6% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00204 | 76.6% | 0.1566% | 1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00088 | 168.1% | -0.1477% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00126 | 114.4% | -0.1444% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00104 | 130.0% | -0.1357% | -1.1% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00177 | 71.9% | 0.1273% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 0.48 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **86,697**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
