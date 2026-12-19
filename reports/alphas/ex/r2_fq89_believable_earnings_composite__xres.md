# r2_fq89_believable_earnings_composite__xres

The composite without pre-revenue research firms (TTM revenue under twice R&D, FQC16): they fail the profit, loss and cash checks by design.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.28 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 11% / 72% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 3.88 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.63 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | -0.03 |
| residual Sharpe after momentum and reversal | 0.30 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.05 |
| rank IC x 100 | 0.36 | 0.63 |
| IC t-stat | 3.88 | 3.81 |
| P&L t-stat, gross, unsmoothed | 0.63 | -0.07 |
| Sharpe, gross, best-net half-life | 0.22 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.20 |
| best-net half-life | 0 | 60 |
| style R² | 0.40 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.30** | -0.05 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.22 | 0.30 | -0.05 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.09 | -0.43 | -0.02 | 0.07 | -0.29 | -0.14 | 0.06 | -0.16 | 0.16 | 0.25 | 0.07 | 0.48 | 0.12 | -0.22 | 0.40 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.22 | -0.27% | 0.39% | 3.1% |
| 2 | -0.18 | 0.16 | -0.30% | 0.31% | 2.5% |
| 5 | -0.21 | 0.12 | -0.34% | 0.29% | 2.3% |
| 10 | -0.23 | 0.08 | -0.38% | 0.27% | 2.2% |
| 20 | -0.26 | 0.06 | -0.42% | 0.26% | 2.1% |
| 40 | -0.23 | 0.09 | -0.37% | 0.26% | 2.0% |
| 60 | -0.22 | 0.10 | -0.34% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.35 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.30 | 0.30 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.16 | -0.69 | -0.16 | -0.69 | -0.16 | -0.69 |
| 2013 | 0.26 | -0.56 | -1.10 | -0.56 | -1.10 | -0.56 | -1.10 |
| 2014 | 0.59 | 0.13 | -0.37 | 0.13 | -0.37 | 0.13 | -0.37 |
| 2015 | 0.61 | 1.33 | 0.88 | 1.33 | 0.88 | 1.33 | 0.88 |
| 2016 | 0.40 | 1.37 | 0.96 | 1.37 | 0.96 | 1.37 | 0.96 |
| 2017 | 0.38 | -0.34 | -0.77 | -0.34 | -0.77 | -0.34 | -0.77 |
| 2018 | 0.50 | 0.88 | 0.47 | 0.88 | 0.47 | 0.88 | 0.47 |
| 2019 | 0.10 | -0.04 | -0.51 | -0.04 | -0.51 | -0.04 | -0.51 |
| 2020 | -0.62 | -1.97 | -2.27 | -1.97 | -2.27 | -1.97 | -2.27 |
| 2021 | 1.06 | 1.98 | 1.70 | 1.98 | 1.70 | 1.98 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: -62% of the gross P&L (11% of the absolute contributions); top 10 names: 72%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.46% against 0.37%).
- Against the market: long side 0.21% a year (Sharpe 0.17), short side 0.14% (Sharpe 0.12; positive = its names lagged the market); long share 61%. Raw: long 8.09%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 195% | 0.72% | 0.88 | 0.31 |
| mid | 18% | 0.07% | 0.08 | 0.33 |
| high | -113% | -0.42% | -0.50 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.057% | 15.4% | 2517 |
| UBNT@2011-10-14 | UI | 0.055% | 14.7% | 2307 |
| TSLA@2010-06-29 | TSLA | -0.051% | -13.8% | 2176 |
| MANH@2004-01-02 | MANH | 0.046% | 12.4% | 2480 |
| MED@2004-01-02 | MED | 0.044% | 12.0% | 2465 |
| ALEX@2004-01-02 | MATX | 0.040% | 10.9% | 2517 |
| ASF@2004-01-02 | NSP | 0.039% | 10.5% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.038% | 10.2% | 1342 |
| CDN@2004-01-02 | CDNS | -0.037% | -10.1% | 2517 |
| DDS@2004-01-02 | DDS | 0.037% | 9.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00167 | 146.0% | 0.2437% | 6.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00113 | 145.0% | -0.1636% | -4.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00138 | 108.3% | 0.1491% | 4.0% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00185 | 62.4% | 0.1156% | 3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00091 | 120.1% | -0.1095% | -3.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00080 | 124.5% | -0.1002% | -2.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00114 | 86.9% | -0.0992% | -2.7% |  |
| 2020-02-25 | TUP@2004-01-02 | TUP | 0.00214 | -45.6% | -0.0976% | -2.6% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.00207 | 44.4% | 0.0918% | 2.5% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00127 | 71.5% | -0.0908% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.35 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **89,217**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
