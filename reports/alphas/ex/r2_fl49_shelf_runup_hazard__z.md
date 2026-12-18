# r2_fl49_shelf_runup_hazard__z

FL49 shelf run-up hazard: minus Open x max(U, 0); Open = the firm's latest non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions with no offering prospectus (424B2/4/5, no note programmes) known since; U = z over the universe of the industry-adjusted log return over the 63 sessions to t-1; others 0, sessions with no live name NaN; z transform (the run-up sizes the short).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -58% / 48% / -28% |
| rank IC (1 session ahead), mean | -0.0078 |
| IC information ratio, annualised | -0.99 |
| IC t-stat (Newey-West, 10 lags) | -3.21 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0069 / -1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 5.8% |
| cost-model cost a year | 3.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 2.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.54 | 0.63 |
| residual Sharpe after momentum and reversal | 0.54 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.77 |
| rank IC x 100 | -0.78 | -0.14 |
| IC t-stat | -3.21 | -0.88 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.83 |
| Sharpe, gross, best-net half-life | 0.45 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.37 |
| best-net half-life | 5 | 2 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.54 | **0.54** | -0.28 | 0.20 | 0.08 |
| unsmoothed (h0) | 0.54 | 0.54 | -0.28 | 0.20 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.12 | 0.02 | 0.00 | -0.01 | -0.26 | -0.07 | -0.07 | -0.10 | 0.09 | 0.12 | 0.20 | 0.12 | -0.08 | 0.11 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.54 | 0.45% | 2.12% | 16.8% |
| 2 | 0.21 | 0.47 | 1.06% | 1.01% | 8.0% |
| 5 | 0.25 | 0.45 | 1.19% | 0.73% | 5.8% |
| 10 | 0.18 | 0.36 | 0.83% | 0.59% | 4.7% |
| 20 | 0.04 | 0.21 | 0.18% | 0.50% | 4.0% |
| 40 | -0.11 | 0.06 | -0.44% | 0.44% | 3.5% |
| 60 | -0.18 | -0.00 | -0.68% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.78 | -0.77 | -0.73 | -0.69 | -0.71 | -0.69 | -0.68 | -0.70 | -0.69 | -0.70 | -0.77 | -0.73 | -0.70 | -0.70 | -0.63 | -0.68 | -0.65 | -0.77 | -0.75 | -0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.89 | -0.99 | -1.61 | -0.99 | -1.61 | -1.30 | -1.57 |
| 2013 | -0.64 | -0.50 | -1.13 | -0.50 | -1.13 | -0.92 | -1.21 |
| 2014 | -1.26 | 0.80 | 0.25 | 0.80 | 0.25 | 0.68 | 0.44 |
| 2015 | -1.29 | 1.43 | 0.90 | 1.43 | 0.90 | 0.91 | 0.70 |
| 2016 | -0.29 | 0.31 | -0.19 | 0.31 | -0.19 | 0.92 | 0.67 |
| 2017 | -0.08 | 0.14 | -0.41 | 0.14 | -0.41 | 1.30 | 1.07 |
| 2018 | -0.78 | -0.60 | -1.09 | -0.60 | -1.09 | -1.00 | -1.21 |
| 2019 | -0.51 | -0.44 | -0.72 | -0.44 | -0.72 | 0.21 | 0.07 |
| 2020 | 0.11 | 2.30 | 1.92 | 2.30 | 1.92 | 1.50 | 1.32 |
| 2021 | -2.13 | 1.73 | 1.26 | 1.73 | 1.26 | 1.18 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.54

- Top 1% of name-days: -58% of the gross P&L (48% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 3.19% against 2.82%).
- Against the market: long side 0.24% a year (Sharpe 0.10), short side 2.58% (Sharpe 0.46; positive = its names lagged the market); long share 9%. Raw: long 8.11%, short -5.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 2.54% | 0.58 | 0.49 |
| mid | -10% | -0.29% | -0.09 | 0.29 |
| high | 20% | 0.57% | 0.29 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.460% | -16.3% | 1553 |
| MRVL@2004-01-02 | MRVL | -0.321% | -11.4% | 2517 |
| LJPC@2004-01-02 | LJPC | 0.240% | 8.5% | 610 |
| IMMU@2004-01-02 |  | -0.230% | -8.2% | 884 |
| OMI@2004-01-02 | OMI | -0.229% | -8.1% | 2367 |
| BXC@2004-12-14 | BXC | 0.228% | 8.1% | 272 |
| STAA@2004-01-02 | STAA | -0.218% | -7.8% | 819 |
| EXTN@2015-11-04 | EXTN | 0.218% | 7.7% | 735 |
| GPRE@2006-03-15 | GPRE | -0.217% | -7.7% | 1827 |
| SRNE@2013-10-25 | SRNE | 0.206% | 7.3% | 843 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.02180 | 193.5% | -4.2184% | -15.0% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.02518 | 79.9% | -2.0134% | -7.2% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.03376 | 46.8% | -1.5809% | -5.6% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | -0.03749 | -40.0% | 1.4995% | 5.3% |  |
| 2021-11-04 | NPTN@2011-02-02 | NPTN | -0.03750 | 38.8% | -1.4552% | -5.2% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.02468 | 59.0% | -1.4549% | -5.2% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.01902 | -74.4% | 1.4143% | 5.0% |  |
| 2018-11-06 | ASTM@2004-01-02 | VCEL | -0.03009 | 44.3% | -1.3324% | -4.7% |  |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | -0.03046 | 42.4% | -1.2927% | -4.6% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | -0.03271 | -35.2% | 1.1505% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.68 | -0.80 |

## Trials

Trials in this window, every evaluation counted: **49,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
