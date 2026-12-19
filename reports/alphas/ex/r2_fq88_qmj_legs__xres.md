# r2_fq88_qmj_legs__xres

The total without pre-revenue research firms (TTM revenue under twice R&D, FQC16): they fail the profit, safety and issuance tests by design.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 12% / 17% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.96 |
| IC t-stat (Newey-West, 10 lags) | 5.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 5.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.54.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.07 |
| residual Sharpe after momentum and reversal | 0.81 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.12 |
| rank IC x 100 | 0.57 | 0.83 |
| IC t-stat | 5.33 | 4.39 |
| P&L t-stat, gross, unsmoothed | 1.65 | 0.18 |
| Sharpe, gross, best-net half-life | 0.65 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | -0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.41 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.81** | -0.06 | -0.05 | 0.03 |
| unsmoothed (h0) | 0.65 | 0.81 | -0.06 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | -0.32 | 0.02 | 0.08 | -0.27 | -0.18 | 0.12 | -0.15 | 0.14 | 0.23 | 0.02 | 0.43 | -0.19 | -0.22 | 0.41 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.65 | 0.56% | 0.38% | 3.0% |
| 2 | 0.25 | 0.55 | 0.46% | 0.30% | 2.4% |
| 5 | 0.21 | 0.49 | 0.38% | 0.28% | 2.2% |
| 10 | 0.19 | 0.47 | 0.35% | 0.27% | 2.1% |
| 20 | 0.18 | 0.45 | 0.33% | 0.26% | 2.1% |
| 40 | 0.16 | 0.43 | 0.29% | 0.25% | 2.0% |
| 60 | 0.16 | 0.43 | 0.29% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.54 | 0.52 | 0.51 | 0.50 | 0.50 | 0.49 | 0.49 | 0.47 | 0.46 | 0.46 | 0.46 | 0.46 | 0.45 | 0.45 | 0.46 | 0.46 | 0.46 | 0.45 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | -0.89 | -1.33 | -0.89 | -1.33 | -0.89 | -1.33 |
| 2013 | 0.05 | -1.99 | -2.48 | -1.99 | -2.48 | -1.99 | -2.48 |
| 2014 | 0.78 | 0.80 | 0.37 | 0.80 | 0.37 | 0.80 | 0.37 |
| 2015 | 0.65 | 1.52 | 1.15 | 1.52 | 1.15 | 1.52 | 1.15 |
| 2016 | 0.79 | 2.13 | 1.78 | 2.13 | 1.78 | 2.13 | 1.78 |
| 2017 | 0.56 | -0.37 | -0.80 | -0.37 | -0.80 | -0.37 | -0.80 |
| 2018 | 1.08 | 2.38 | 2.00 | 2.38 | 2.00 | 2.38 | 2.00 |
| 2019 | -0.16 | -0.74 | -1.15 | -0.74 | -1.15 | -0.74 | -1.15 |
| 2020 | -0.21 | -0.39 | -0.66 | -0.39 | -0.66 | -0.39 | -0.66 |
| 2021 | 1.61 | 2.81 | 2.54 | 2.81 | 2.54 | 2.81 | 2.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -46% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.23% against 1.19%).
- Against the market: long side 0.89% a year (Sharpe 0.66), short side 0.31% (Sharpe 0.24; positive = its names lagged the market); long share 74%. Raw: long 8.77%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 0.98% | 1.11 | 0.31 |
| mid | 10% | 0.12% | 0.13 | 0.34 |
| high | 8% | 0.10% | 0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.081% | -6.8% | 2176 |
| MED@2004-01-02 | MED | 0.070% | 5.9% | 2465 |
| TWP@2004-01-02 | TREX | 0.064% | 5.3% | 2471 |
| DXCM@2005-04-14 | DXCM | -0.055% | -4.6% | 2479 |
| MANH@2004-01-02 | MANH | 0.053% | 4.5% | 2480 |
| NVDA@2004-01-02 | NVDA | 0.052% | 4.3% | 2517 |
| HEES@2006-01-31 | HEES | 0.051% | 4.2% | 2307 |
| SWKS@2004-01-02 | SWKS | 0.049% | 4.1% | 2517 |
| USNA@2004-01-02 | USNA | 0.046% | 3.8% | 2466 |
| PODD@2007-05-15 | PODD | -0.046% | -3.8% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00148 | 114.4% | -0.1693% | -1.4% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00211 | 76.6% | 0.1614% | 1.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00200 | 71.9% | 0.1438% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00110 | 112.4% | -0.1234% | -1.0% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00169 | 73.1% | 0.1233% | 1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00182 | 66.2% | 0.1203% | 1.0% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00192 | -62.3% | 0.1198% | 1.0% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00208 | 57.1% | 0.1188% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00080 | 145.0% | -0.1165% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00085 | 134.8% | -0.1152% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.47 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **87,131**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
