# r2_fs77_cfo_reclass_up__ev63

As the main score, events of the last 63 sessions (a fast reaction).

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.66 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.66 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 172% / 45% / 115% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0037 / -0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 1.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.85 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.27 | 0.46 |
| residual Sharpe after momentum and reversal | 0.66 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.86 |
| rank IC x 100 | -0.07 | 0.13 |
| IC t-stat | -0.34 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.86 | 1.46 |
| Sharpe, gross, best-net half-life | 0.66 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.70 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.66** | -0.05 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.25 | -0.02 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.02 | -0.07 | 0.08 | 0.02 | -0.05 | -0.05 | -0.02 | 0.03 | 0.08 | 0.07 | 0.09 | -0.01 | -0.04 | 0.03 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.27 | -0.09% | 0.81% | 6.4% |
| 2 | 0.19 | 0.43 | 0.67% | 0.59% | 4.7% |
| 5 | 0.22 | 0.43 | 0.78% | 0.49% | 3.9% |
| 10 | 0.36 | 0.55 | 1.22% | 0.43% | 3.4% |
| 20 | 0.42 | 0.61 | 1.39% | 0.39% | 3.1% |
| 40 | 0.47 | 0.66 | 1.44% | 0.35% | 2.8% |
| 60 | 0.44 | 0.63 | 1.30% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.05 | -0.02 | -0.00 | 0.01 | 0.06 | 0.05 | 0.04 | -0.02 | 0.00 | -0.02 | 0.07 | -0.04 | -0.08 | -0.09 | -0.17 | -0.19 | -0.16 | -0.16 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.46 | -1.72 | -1.33 | -1.70 | -1.46 | -1.72 |
| 2013 | -0.05 | 2.10 | 1.85 | -0.17 | -0.59 | 2.10 | 1.85 |
| 2014 | -0.68 | 1.89 | 1.61 | 1.92 | 1.46 | 1.89 | 1.61 |
| 2015 | -0.10 | -0.07 | -0.28 | 1.16 | 0.82 | -0.07 | -0.28 |
| 2016 | 0.62 | 1.70 | 1.50 | 1.25 | 0.97 | 1.70 | 1.50 |
| 2017 | 1.27 | 0.45 | 0.18 | -0.37 | -0.88 | 0.45 | 0.18 |
| 2018 | 5.39 | -0.51 | -0.71 | -1.41 | -1.50 | -0.51 | -0.71 |
| 2019 | -0.93 | -0.02 | -0.17 | -0.22 | -0.48 | -0.02 | -0.17 |
| 2020 | -0.93 | 0.47 | 0.32 | 0.26 | 0.05 | 0.47 | 0.32 |
| 2021 | -0.38 | 1.63 | 1.47 | 0.30 | 0.03 | 1.63 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: 172% of the gross P&L (45% of the absolute contributions); top 10 names: 115%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.98% against 2.01%).
- Against the market: long side 0.77% a year (Sharpe 0.31), short side 1.27% (Sharpe 0.52; positive = its names lagged the market); long share 38%. Raw: long 8.56%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.56% | 0.73 | 0.29 |
| mid | 23% | 0.47% | 0.24 | 0.28 |
| high | -1% | -0.01% | -0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.398% | 19.7% | 1688 |
| PETD@2004-01-02 | PDCE | 0.371% | 18.4% | 2234 |
| AMD@2004-01-02 | AMD | 0.301% | 15.0% | 1291 |
| TSLA@2010-06-29 | TSLA | 0.265% | 13.2% | 2237 |
| CATS@2017-04-26 | OTRK | 0.262% | 13.0% | 315 |
| DVN@2004-01-02 | DVN | 0.238% | 11.8% | 2276 |
| NPO@2004-01-02 | NPO | 0.233% | 11.6% | 2237 |
| EBIX@2004-01-02 | EBIX | 0.230% | 11.4% | 2224 |
| VLY@2004-01-02 | VLY | 0.224% | 11.1% | 2276 |
| ESV@2004-01-02 |  | -0.195% | -9.7% | 1499 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.04288 | -39.7% | 1.7010% | 8.5% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.03035 | -39.9% | -1.2106% | -6.0% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.03238 | 35.8% | 1.1590% | 5.8% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02451 | -44.5% | 1.0908% | 5.4% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02545 | 38.3% | -0.9750% | -4.8% |  |
| 2021-11-08 | BLNK@2018-02-14 | BLNK | 0.03533 | 24.3% | 0.8573% | 4.3% |  |
| 2020-03-18 | SERV@2014-06-26 | SERV | 0.03590 | -23.6% | -0.8464% | -4.2% |  |
| 2020-03-10 | MTW@2004-01-02 | MTW | -0.03989 | 21.0% | -0.8393% | -4.2% |  |
| 2020-03-16 | FMC@2004-01-02 | FMC | 0.04297 | -19.4% | -0.8317% | -4.1% |  |
| 2020-03-09 | MTW@2004-01-02 | MTW | -0.04035 | -20.5% | 0.8274% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 193% of the gross P&L (52% of the absolute contributions); top 10 names: 157%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.98% against 0.93%).
- Against the market: long side 0.12% a year (Sharpe 0.04), short side 0.82% (Sharpe 0.29; positive = its names lagged the market); long share 13%. Raw: long 7.73%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 186% | 1.73% | 0.69 | 0.27 |
| mid | -18% | -0.16% | -0.08 | 0.26 |
| high | -69% | -0.64% | -0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.300% | 32.2% | 2095 |
| TSLA@2010-06-29 | TSLA | 0.278% | 29.9% | 2098 |
| EBIX@2004-01-02 | EBIX | 0.269% | 28.9% | 2085 |
| UHS@2004-01-02 | UHS | -0.241% | -25.8% | 2137 |
| AMD@2004-01-02 | AMD | 0.224% | 24.1% | 1153 |
| EXAS@2004-01-02 | EXAS | 0.221% | 23.8% | 2089 |
| ESV@2004-01-02 |  | -0.219% | -23.5% | 1442 |
| VLY@2004-01-02 | VLY | 0.217% | 23.3% | 2137 |
| CRMT@2004-01-02 | CRMT | 0.210% | 22.6% | 1082 |
| UNT@2004-01-02 | UNT | 0.204% | 21.9% | 1589 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.05038 | -42.5% | -2.1408% | -23.0% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.05031 | -37.4% | -1.8815% | -20.2% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.04184 | -35.2% | -1.4745% | -15.9% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.03299 | -39.7% | 1.3085% | 14.1% |  |
| 2020-03-19 | UHS@2004-01-02 | UHS | 0.04326 | 25.3% | 1.0960% | 11.8% |  |
| 2020-03-24 | CRMT@2004-01-02 | CRMT | 0.04092 | 25.6% | 1.0481% | 11.3% |  |
| 2020-03-09 | ENSG@2007-11-09 | ENSG | -0.05310 | -18.5% | 0.9834% | 10.6% |  |
| 2020-03-16 | UHS@2004-01-02 | UHS | 0.04185 | -22.3% | -0.9315% | -10.0% |  |
| 2020-04-01 | ENSG@2007-11-09 | ENSG | -0.04096 | -22.3% | 0.9136% | 9.8% |  |
| 2020-04-29 | MUR@2004-01-02 | MUR | 0.03487 | 26.2% | 0.9125% | 9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.20 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **31,544**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
