# r2_ea71_runup_reversal_into_release__lb1_1530_plain_w10

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(10), all reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.58** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.64 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.48 / -0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 87% / 46% / 27% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.08 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | -5.70 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 67.9% |
| cost-model cost a year | 46.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 9.89% / -0.06% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.58 | 1.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.06 | -0.34 |
| residual Sharpe after momentum and reversal | 1.64 | 1.53 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 1.70 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 0.54 | 0.36 |
| P&L t-stat, gross, unsmoothed | -0.08 | -0.53 |
| Sharpe, gross, best-net half-life | 1.58 | 1.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.60 |
| best-net half-life | 2 | 2 |
| style R² | 0.19 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.58 | **1.64** | -0.05 | 0.57 | 0.15 |
| unsmoothed (h0) | -0.06 | -0.08 | -0.00 | 0.25 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.19 | 0.01 | 0.08 | -0.07 | 0.05 | -0.06 | -0.38 | -0.01 | -0.16 | -0.06 | -0.02 | -0.01 | -0.03 | 0.08 | 0.19 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | -0.06 | -18.44% | 17.68% | 140.3% |
| 2 | 0.16 | 1.58 | 1.02% | 8.56% | 67.9% |
| 5 | -0.14 | 1.13 | -0.53% | 4.60% | 36.5% |
| 10 | -0.17 | 0.89 | -0.50% | 2.89% | 23.0% |
| 20 | -0.05 | 0.75 | -0.15% | 1.99% | 15.8% |
| 40 | 0.04 | 0.65 | 0.12% | 1.48% | 11.8% |
| 60 | 0.03 | 0.56 | 0.08% | 1.29% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.21 | 0.26 | -0.13 | -0.11 | 0.10 | 0.31 | -0.21 | -0.15 | -0.12 | -0.06 | 0.01 | -0.24 | -0.07 | 0.07 | 0.11 | -0.01 | -0.03 | -0.24 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.08 | 1.73 | 0.27 | 0.49 | -1.57 | 1.73 | 0.27 |
| 2023 | 0.23 | 1.44 | 0.07 | -0.60 | -2.63 | 1.44 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.58

- Top 1% of name-days: 87% of the gross P&L (46% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 8.95% against 9.82%).
- Against the market: long side 9.89% a year (Sharpe 1.76), short side -0.06% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 10.81%, short -0.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 3.09% | 0.77 | 0.33 |
| mid | 33% | 3.24% | 0.90 | 0.31 |
| high | 36% | 3.49% | 1.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCS@2004-01-02 | SCS | 1.476% | 15.0% | 456 |
| GME@2004-01-02 | GME | 1.221% | 12.4% | 456 |
| MLHR@2004-01-02 | MLKN | -1.174% | -12.0% | 456 |
| PHR@2019-07-18 | PHR | 1.164% | 11.8% | 451 |
| JBL@2004-01-02 | JBL | 1.139% | 11.6% | 461 |
| METH@2004-01-09 | MEI | -0.975% | -9.9% | 469 |
| VRNT@2004-01-02 | VRNT | -0.870% | -8.9% | 450 |
| ACCD@2020-07-02 | ACCD | -0.815% | -8.3% | 501 |
| SMAR@2018-04-27 | SMAR | 0.775% | 7.9% | 461 |
| CXM@2021-06-23 | CXM | 0.759% | 7.7% | 146 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00623 | 259.7% | 1.6176% | 8.3% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.03702 | -33.5% | 1.2392% | 6.3% |  |
| 2023-09-20 | SCS@2004-01-02 | SCS | 0.06043 | 19.3% | 1.1662% | 6.0% |  |
| 2023-09-07 | VRNT@2004-01-02 | VRNT | 0.05733 | -19.4% | -1.1143% | -5.7% |  |
| 2023-09-07 | PHR@2019-07-18 | PHR | -0.04982 | -22.1% | 1.1014% | 5.6% |  |
| 2023-06-13 | METH@2004-01-09 | MEI | 0.06037 | -18.1% | -1.0944% | -5.6% |  |
| 2023-06-29 | GBX@2004-01-02 | GBX | -0.03267 | 31.8% | -1.0401% | -5.3% |  |
| 2023-09-28 | JBL@2004-01-02 | JBL | 0.05515 | 18.8% | 1.0367% | 5.3% |  |
| 2022-09-01 | SMTC@2004-01-02 | SMTC | 0.03755 | -27.1% | -1.0196% | -5.2% |  |
| 2023-12-13 | ABM@2004-01-02 | ABM | -0.05112 | 17.9% | -0.9151% | -4.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 265% of the gross P&L (33% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe -0.03 (return a year -0.29% against -0.51%).
- Against the market: long side 6.07% a year (Sharpe 0.81), short side -6.58% (Sharpe -0.86; positive = its names lagged the market); long share -1184%. Raw: long 9.12%, short -9.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 368% | -1.88% | -0.37 | 0.31 |
| mid | -886% | 4.53% | 0.91 | 0.31 |
| high | 618% | -3.16% | -0.61 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AI@2020-12-09 | AI | -1.830% | 357.7% | 100 |
| DOMO@2018-06-29 | DOMO | 1.510% | -295.3% | 94 |
| MLHR@2004-01-02 | MLKN | -1.485% | 290.3% | 54 |
| COUP@2016-10-06 |  | 1.404% | -274.5% | 47 |
| GME@2004-01-02 | GME | 1.292% | -252.6% | 86 |
| ZS@2018-03-16 | ZS | -1.280% | 250.3% | 104 |
| METH@2004-01-09 | MEI | -1.212% | 237.0% | 94 |
| SCS@2004-01-02 | SCS | 1.200% | -234.6% | 60 |
| CPAA@2016-09-15 | SMPL | 1.116% | -218.2% | 81 |
| GTLB@2021-10-14 | GTLB | -1.081% | 211.4% | 55 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-09-09 | ZS@2018-03-16 | ZS | -0.15347 | 21.9% | -3.3579% | 330.2% |  |
| 2022-12-12 | COUP@2016-10-06 | COUP | 0.10253 | 26.7% | 2.7346% | -268.9% |  |
| 2023-06-06 | GTLB@2021-10-14 | GTLB | -0.06000 | 31.2% | -1.8711% | 184.0% |  |
| 2023-09-07 | DSW@2005-06-29 | DBI | 0.08311 | 22.0% | 1.8256% | -179.5% |  |
| 2023-06-02 | S@2021-06-30 | S | 0.04656 | -35.1% | -1.6358% | 160.9% |  |
| 2022-09-09 | DOCU@2018-04-27 | DOCU | 0.14179 | 10.5% | 1.4901% | -146.5% |  |
| 2022-09-01 | NTNX@2016-09-30 | NTNX | 0.05063 | 29.1% | 1.4750% | -145.0% |  |
| 2022-06-10 | ADBE@2004-01-02 | ADBE | -0.18545 | -7.6% | 1.4169% | -139.3% |  |
| 2023-06-08 | SMAR@2018-04-27 | SMAR | 0.07928 | -17.5% | -1.3850% | 136.2% |  |
| 2023-12-08 | HCP@2021-12-09 | HCP | 0.08305 | -16.4% | -1.3642% | 134.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.24 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **5,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
