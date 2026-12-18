# r2_in5_buy_breadth__seas

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB minus SEAS(NB), the mean NB of the windows ending 252, 504 and 756 sessions before (variant e); W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.53 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 139% / 14% / -69% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0038 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | -0.06 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.08 | -0.22 |
| residual Sharpe after momentum and reversal | 0.53 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.10 |
| rank IC x 100 | 0.37 | 0.24 |
| IC t-stat | 1.83 | 1.26 |
| P&L t-stat, gross, unsmoothed | 0.10 | -0.28 |
| Sharpe, gross, best-net half-life | 0.32 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.53** | -0.18 | -0.01 | 0.29 |
| unsmoothed (h0) | 0.08 | 0.21 | -0.14 | -0.03 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.28 | 0.02 | 0.25 | 0.06 | 0.19 | -0.55 | -0.04 | -0.04 | -0.23 | -0.16 | -0.31 | -0.29 | -0.30 | 0.02 | 0.46 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.08 | -1.68% | 1.57% | 12.4% |
| 2 | -0.83 | -0.01 | -1.38% | 1.12% | 8.9% |
| 5 | -0.56 | 0.12 | -0.94% | 0.89% | 7.1% |
| 10 | -0.37 | 0.20 | -0.63% | 0.72% | 5.7% |
| 20 | -0.17 | 0.30 | -0.30% | 0.57% | 4.5% |
| 40 | -0.11 | 0.30 | -0.18% | 0.47% | 3.7% |
| 60 | -0.06 | 0.32 | -0.11% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.38 | 0.31 | 0.24 | 0.13 | 0.06 | 0.06 | 0.02 | -0.01 | -0.03 | -0.06 | -0.03 | -0.06 | -0.03 | -0.02 | -0.00 | -0.05 | -0.10 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.68 | 0.23 | -0.13 | -0.54 | -1.61 | 0.23 | -0.13 |
| 2023 | 0.05 | 0.44 | 0.02 | 0.73 | -0.36 | 0.44 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: 139% of the gross P&L (14% of the absolute contributions); top 10 names: -69%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.89% against 0.56%).
- Against the market: long side 0.62% a year (Sharpe 0.70), short side -0.05% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 1.53%, short -0.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.56% | 0.58 | 0.35 |
| mid | -28% | -0.16% | -0.16 | 0.34 |
| high | 28% | 0.16% | 0.17 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HMST@2012-02-10 | HMST | 0.227% | 40.4% | 461 |
| SI@2019-11-07 | SI | 0.206% | 36.6% | 314 |
| PRVB@2018-07-24 |  | -0.205% | -36.5% | 81 |
| RETA@2016-05-26 |  | -0.198% | -35.2% | 439 |
| CUTR@2004-03-31 | CUTR | 0.176% | 31.4% | 461 |
| CVNA@2017-04-28 | CVNA | -0.127% | -22.6% | 481 |
| MCB@2017-11-08 | MCB | -0.124% | -22.1% | 146 |
| MAXR@2017-10-10 |  | -0.116% | -20.7% | 355 |
| NFE@2019-01-31 | NFE | -0.114% | -20.2% | 501 |
| AXSM@2015-11-19 | AXSM | -0.112% | -20.0% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00182 | 259.7% | -0.4723% | -42.3% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00175 | 198.9% | -0.3475% | -31.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00207 | 124.8% | -0.2588% | -23.2% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00192 | -74.6% | 0.1430% | 12.8% |  |
| 2023-11-28 | CABA@2019-10-25 | CABA | -0.00404 | -26.8% | 0.1081% | 9.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00111 | 97.0% | -0.1076% | -9.6% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00156 | -67.2% | -0.1049% | -9.4% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00038 | 268.1% | 0.1010% | 9.0% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00286 | -35.0% | 0.1002% | 9.0% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00185 | 52.2% | -0.0966% | -8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -1783% of the gross P&L (17% of the absolute contributions); top 10 names: 166%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.39% against 0.13%).
- Against the market: long side 0.95% a year (Sharpe 0.70), short side -0.83% (Sharpe -0.42; positive = its names lagged the market); long share 819%. Raw: long 1.87%, short -1.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 344% | 0.46% | 0.44 | 0.36 |
| mid | 28% | 0.04% | 0.04 | 0.33 |
| high | -272% | -0.36% | -0.37 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BBBY@2004-01-02 | BBBY | 0.278% | 209.6% | 190 |
| AXSM@2015-11-19 | AXSM | -0.223% | -167.6% | 501 |
| CVNA@2017-04-28 | CVNA | -0.220% | -165.6% | 481 |
| BBIO@2019-06-27 | BBIO | -0.215% | -162.1% | 501 |
| SI@2019-11-07 | SI | 0.172% | 129.4% | 314 |
| VTYX@2021-10-21 | VTYX | 0.167% | 125.5% | 230 |
| AAOI@2013-09-26 | AAOI | -0.155% | -116.7% | 82 |
| HMST@2012-02-10 | HMST | 0.145% | 108.8% | 461 |
| RYTM@2017-10-05 | RYTM | 0.136% | 102.5% | 437 |
| LOB@2015-07-23 | LOB | 0.136% | 102.1% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00333 | -80.6% | 0.2688% | 101.8% | yes |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00274 | 81.7% | -0.2241% | -84.9% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00170 | 124.8% | -0.2124% | -80.4% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | -0.00287 | 71.8% | -0.2063% | -78.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | 0.00253 | -80.4% | -0.2031% | -76.9% | yes |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00186 | 97.0% | -0.1809% | -68.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00144 | 118.4% | -0.1707% | -64.6% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00216 | -67.2% | -0.1450% | -54.9% |  |
| 2023-11-02 | SBGI@2004-01-02 | SBGI | 0.00395 | 34.3% | 0.1354% | 51.3% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.00262 | -50.6% | 0.1325% | 50.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.60 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **2,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
