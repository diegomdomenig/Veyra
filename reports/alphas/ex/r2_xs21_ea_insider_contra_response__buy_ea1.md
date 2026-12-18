# r2_xs21_ea_insider_contra_response__buy_ea1

As __buy with EA1's release table (Benzinga / 8-K 2.02 known session) and its consensus surprise sz in place of the SEC events and S.

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7526% / 32% / 1043% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / -0.02% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | 0.10 |
| residual Sharpe after momentum and reversal | 0.09 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.11 |
| rank IC x 100 | 0.38 | 0.07 |
| IC t-stat | 2.11 | 0.51 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.31 |
| Sharpe, gross, best-net half-life | -0.12 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.26 |
| best-net half-life | 20 | 20 |
| style R² | 0.36 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **0.09** | -0.20 | 0.07 | 0.16 |
| unsmoothed (h0) | 0.02 | 0.09 | -0.20 | 0.07 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.17 | -0.19 | -0.06 | 0.06 | 0.01 | -0.50 | -0.14 | -0.24 | -0.10 | 0.26 | 0.31 | 0.26 | 0.32 | -0.21 | 0.36 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.02 | -1.63% | 1.46% | 11.6% |
| 2 | -0.66 | -0.13 | -1.53% | 0.99% | 7.9% |
| 5 | -0.69 | -0.27 | -1.62% | 0.75% | 6.0% |
| 10 | -0.46 | -0.13 | -1.08% | 0.54% | 4.3% |
| 20 | -0.42 | -0.12 | -0.96% | 0.44% | 3.5% |
| 40 | -0.45 | -0.17 | -0.98% | 0.37% | 3.0% |
| 60 | -0.48 | -0.20 | -1.00% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.36 | 0.42 | 0.47 | 0.55 | 0.51 | 0.52 | 0.47 | 0.47 | 0.54 | 0.59 | 0.55 | 0.52 | 0.50 | 0.45 | 0.44 | 0.43 | 0.44 | 0.33 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 0.74 | 0.09 | 0.74 | 0.09 | 0.04 | -0.27 |
| 2013 | 0.63 | 0.34 | -0.57 | 0.34 | -0.57 | 0.71 | 0.35 |
| 2014 | 0.84 | 0.07 | -0.91 | 0.07 | -0.91 | -0.30 | -0.70 |
| 2015 | 0.36 | -1.21 | -1.96 | -1.21 | -1.96 | -1.49 | -1.79 |
| 2016 | -0.52 | 0.99 | 0.22 | 0.99 | 0.22 | 1.63 | 1.29 |
| 2017 | -0.09 | -0.47 | -1.21 | -0.47 | -1.21 | -0.35 | -0.68 |
| 2018 | -0.07 | -1.42 | -2.22 | -1.42 | -2.22 | -0.84 | -1.16 |
| 2019 | 1.28 | 1.27 | 0.47 | 1.27 | 0.47 | 0.85 | 0.55 |
| 2020 | 0.56 | 0.05 | -0.45 | 0.05 | -0.45 | -0.38 | -0.62 |
| 2021 | 0.32 | -0.08 | -0.67 | -0.08 | -0.67 | -0.58 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: 7526% of the gross P&L (32% of the absolute contributions); top 10 names: 1043%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.17% against 0.05%).
- Against the market: long side -0.11% a year (Sharpe -0.04), short side 0.14% (Sharpe 0.09; positive = its names lagged the market); long share -325%. Raw: long 6.86%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1579% | 0.81% | 0.55 | 0.31 |
| mid | -1433% | -0.74% | -0.53 | 0.29 |
| high | -45% | -0.02% | -0.02 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.143% | 277.2% | 466 |
| FCEL@2004-01-02 | FCEL | -0.107% | -208.4% | 226 |
| VRX@2004-01-02 | BHC | 0.102% | 197.5% | 2223 |
| PLCE@2004-01-02 | PLCE | 0.096% | 185.3% | 2223 |
| PAH@2014-01-23 | ESI | -0.095% | -185.0% | 1613 |
| RGS@2004-01-02 | RGS | 0.091% | 177.3% | 2126 |
| CCL@2004-01-02 | CCL | 0.082% | 159.4% | 2223 |
| KFY@2004-01-02 | KFY | 0.080% | 154.5% | 2223 |
| MAXR@2017-10-10 | MAXR | 0.075% | 144.6% | 685 |
| FOSL@2004-01-02 | FOSL | 0.072% | 140.4% | 1818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00945 | 95.1% | 0.8984% | 174.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00930 | 62.1% | 0.5774% | 112.2% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.01328 | 39.3% | 0.5218% | 101.4% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00808 | -58.3% | -0.4708% | -91.5% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | 0.01501 | 28.4% | 0.4261% | 82.8% |  |
| 2019-07-19 | DDS@2004-01-02 | DDS | 0.01736 | 24.0% | 0.4164% | 80.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00339 | 114.4% | -0.3882% | -75.4% |  |
| 2013-10-15 | MCP@2010-07-29 | MCP | 0.01792 | -21.4% | -0.3837% | -74.5% |  |
| 2018-10-18 | MJES@2005-01-26 | PTE | 0.02204 | -17.1% | -0.3759% | -73.0% |  |
| 2016-08-09 | VRX@2004-01-02 | VRX | 0.01408 | 25.4% | 0.3582% | 69.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.41 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **43,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
