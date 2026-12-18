# r2_ma26_aday_beta_spread__w1000_daily

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: 1,000-session window, every session (standing characteristic).

Family MA, catalogue idea MA26; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -62% / 11% / 16% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.58 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.82 | 0.54 |
| residual Sharpe after momentum and reversal | 0.90 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.53 |
| rank IC x 100 | 0.20 | -0.15 |
| IC t-stat | 1.01 | -0.45 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.78 |
| Sharpe, gross, best-net half-life | 0.78 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.39 |
| best-net half-life | 2 | 60 |
| style R² | 0.33 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.90** | -0.03 | -0.09 | 0.04 |
| unsmoothed (h0) | 0.82 | 0.90 | -0.03 | -0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.17 | -0.36 | -0.04 | -0.05 | -0.29 | -0.13 | 0.16 | -0.20 | 0.21 | 0.12 | 0.13 | 0.36 | 0.14 | -0.19 | 0.33 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.45 | 0.82 | 0.80% | 0.43% | 3.4% |
| 2 | 0.46 | 0.78 | 0.81% | 0.33% | 2.6% |
| 5 | 0.45 | 0.76 | 0.80% | 0.30% | 2.4% |
| 10 | 0.42 | 0.73 | 0.75% | 0.29% | 2.3% |
| 20 | 0.36 | 0.67 | 0.62% | 0.28% | 2.2% |
| 40 | 0.31 | 0.62 | 0.52% | 0.27% | 2.2% |
| 60 | 0.30 | 0.61 | 0.50% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.16 | 0.15 | 0.16 | 0.17 | 0.18 | 0.19 | 0.19 | 0.15 | 0.15 | 0.16 | 0.13 | 0.15 | 0.14 | 0.14 | 0.15 | 0.18 | 0.18 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.40 | 1.64 | 1.24 | 1.64 | 1.24 | 1.62 | 1.28 |
| 2023 | -0.01 | -0.06 | -0.41 | -0.06 | -0.41 | -0.12 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: -62% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.41% against 1.48%).
- Against the market: long side 0.87% a year (Sharpe 0.59), short side 0.62% (Sharpe 0.58; positive = its names lagged the market); long share 59%. Raw: long 1.77%, short -0.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.89% | 0.77 | 0.33 |
| mid | 13% | 0.19% | 0.22 | 0.33 |
| high | 27% | 0.40% | 0.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.152% | 10.3% | 378 |
| SI@2019-11-07 | SI | 0.134% | 9.1% | 284 |
| PRVB@2018-07-24 |  | -0.112% | -7.6% | 81 |
| FRC@2010-12-09 |  | -0.103% | -7.0% | 333 |
| ELF@2016-09-22 | ELF | -0.095% | -6.4% | 501 |
| NVAX@2004-01-02 | NVAX | 0.095% | 6.4% | 501 |
| CDLX@2018-02-09 | CDLX | 0.089% | 6.0% | 293 |
| GSAH@2018-07-30 | VRT | -0.089% | -6.0% | 501 |
| BLI@2004-01-02 | BIG | 0.084% | 5.7% | 461 |
| BBIO@2019-06-27 | BBIO | 0.076% | 5.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00098 | 259.7% | -0.2539% | -8.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00172 | -67.2% | 0.1155% | 3.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00057 | 135.8% | 0.0776% | 2.6% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00132 | -57.7% | 0.0764% | 2.6% |  |
| 2022-08-03 | PING@2019-09-19 | PING | -0.00118 | 60.7% | -0.0715% | -2.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00083 | -83.1% | 0.0689% | 2.3% | yes |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00080 | -80.4% | 0.0644% | 2.2% | yes |
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00123 | 49.9% | 0.0612% | 2.1% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00115 | 52.2% | -0.0602% | -2.1% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00079 | 75.9% | 0.0601% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.21 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **4,628**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
