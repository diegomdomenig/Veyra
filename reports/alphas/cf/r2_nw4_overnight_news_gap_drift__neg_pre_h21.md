# r2_nw4_overnight_news_gap_drift__neg_pre_h21

As __neg_h21 with the article on t's calendar day before 09:30 only (PRE slot: the event study's strongest drift).

Family NW, catalogue idea NW4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.09 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.05 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 22% / 65% |
| rank IC (1 session ahead), mean | -0.0068 |
| IC information ratio, annualised | -0.99 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0170 / 2.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.78% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.14% / 2.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 1.24 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.21 | 0.23 |
| residual Sharpe after momentum and reversal | 1.09 | 1.38 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 1.22 |
| rank IC x 100 | -0.68 | -0.68 |
| IC t-stat | -1.13 | -1.35 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.29 |
| Sharpe, gross, best-net half-life | 1.10 | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 0.98 |
| best-net half-life | 40 | 40 |
| style R² | 0.18 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.10 | **1.09** | 0.14 | 0.01 | 0.11 |
| unsmoothed (h0) | 0.21 | 0.20 | 0.04 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.13 | 0.08 | -0.08 | -0.16 | 0.29 | 0.03 | 0.03 | 0.19 | -0.04 | 0.05 | 0.28 | 0.10 | 0.07 | 0.18 | 0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.21 | -1.29% | 1.74% | 13.8% |
| 2 | -0.42 | 0.02 | -1.22% | 1.11% | 8.8% |
| 5 | -0.02 | 0.39 | -0.04% | 0.91% | 7.2% |
| 10 | -0.33 | 0.05 | -0.85% | 0.77% | 6.1% |
| 20 | -0.21 | 0.13 | -0.52% | 0.62% | 4.9% |
| 40 | 0.80 | 1.10 | 1.78% | 0.44% | 3.5% |
| 60 | 0.66 | 0.96 | 1.46% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.68 | -0.58 | -0.58 | -0.73 | -0.48 | -0.41 | -0.72 | -0.79 | -0.96 | -0.57 | -0.28 | -0.46 | -0.50 | -0.07 | -0.04 | -0.33 | -0.52 | -0.31 | -0.26 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.82 | 0.36 | 0.05 | -0.01 | -0.73 | 0.36 | 0.05 |
| 2023 | -0.47 | 2.00 | 1.68 | 0.49 | -0.07 | 2.00 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.10

- Top 1% of name-days: 49% of the gross P&L (22% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 2.19% against 2.47%).
- Against the market: long side -0.14% a year (Sharpe -0.10), short side 2.61% (Sharpe 0.97; positive = its names lagged the market); long share -6%. Raw: long 0.75%, short 1.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.50% | 0.40 | 0.26 |
| mid | 111% | 2.73% | 2.03 | 0.32 |
| high | -31% | -0.76% | -0.60 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAKD@2015-12-18 | CENN | 0.561% | 22.7% | 20 |
| FRC@2010-12-09 |  | 0.457% | 18.5% | 333 |
| TGTX@2013-05-30 | TGTX | 0.394% | 16.0% | 416 |
| MAXN@2020-08-27 | MAXN | 0.374% | 15.2% | 272 |
| TPTX@2019-04-17 |  | -0.339% | -13.7% | 168 |
| ICPT@2012-10-11 |  | -0.336% | -13.6% | 482 |
| NVAX@2004-01-02 | NVAX | 0.329% | 13.3% | 501 |
| COIN@2021-04-14 | COIN | -0.298% | -12.1% | 438 |
| VIH@2020-11-19 | BKKT | 0.259% | 10.5% | 64 |
| CUTR@2004-03-31 | CUTR | 0.200% | 8.1% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00534 | 118.4% | -0.6321% | -12.9% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00788 | 79.2% | -0.6240% | -12.7% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00443 | -61.8% | 0.2741% | 5.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00101 | 268.1% | 0.2706% | 5.5% |  |
| 2022-01-14 | NAKD@2015-12-18 | CENN | -0.01078 | 21.8% | -0.2354% | -4.8% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00286 | 81.7% | -0.2333% | -4.8% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | -0.00471 | 49.3% | -0.2326% | -4.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00108 | 198.9% | 0.2155% | 4.4% |  |
| 2023-10-31 | AVII@2004-01-02 | SRPT | -0.00558 | -37.5% | 0.2091% | 4.3% |  |
| 2023-06-12 | KDNY@2020-10-06 | KDNY | -0.00356 | 58.3% | -0.2074% | -4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 159% of the gross P&L (41% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.06% against 0.61%).
- Against the market: long side -0.93% a year (Sharpe -0.54), short side 1.50% (Sharpe 0.42; positive = its names lagged the market); long share -164%. Raw: long -0.13%, short 0.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.57% | 0.33 | 0.18 |
| mid | 160% | 0.98% | 0.56 | 0.21 |
| high | -153% | -0.93% | -0.49 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.559% | -91.9% | 325 |
| SBNY@2004-03-23 |  | 0.514% | 84.5% | 254 |
| NGM@2019-04-04 | NGM | -0.466% | -76.5% | 231 |
| FCBP@2004-01-02 |  | -0.398% | -65.4% | 325 |
| NAKD@2015-12-18 | CENN | 0.392% | 64.5% | 20 |
| RYTM@2017-10-05 | RYTM | -0.389% | -63.9% | 298 |
| SIVB@2004-01-02 |  | 0.347% | 57.0% | 254 |
| EPAM@2012-02-08 | EPAM | -0.335% | -55.1% | 325 |
| PACB@2010-10-27 | PACB | 0.335% | 55.0% | 319 |
| NTLA@2016-05-06 | NTLA | 0.312% | 51.3% | 325 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | SBNY@2004-03-23 |  | -0.01376 | -55.0% | 0.7566% | 62.5% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.01292 | -55.0% | 0.7108% | 58.7% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | -0.01348 | 39.9% | -0.5372% | -44.4% |  |
| 2022-11-03 | AUPH@2014-09-02 | AUPH | -0.01615 | -31.9% | 0.5156% | 42.6% |  |
| 2023-05-03 | SMCI@2007-03-29 | SMCI | -0.01684 | 28.3% | -0.4760% | -39.3% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.01596 | -29.7% | 0.4743% | 39.2% |  |
| 2022-12-16 | GOSS@2019-02-08 | GOSS | -0.01216 | 30.0% | -0.3647% | -30.1% |  |
| 2022-05-24 | AVYA@2018-01-17 | AVYA | -0.01611 | -21.7% | 0.3489% | 28.8% |  |
| 2022-04-13 | TPTX@2019-04-17 | TPTX | -0.01257 | 25.1% | -0.3158% | -26.1% |  |
| 2022-12-19 | GOSS@2019-02-08 | GOSS | -0.01223 | -25.6% | 0.3136% | 25.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.63 | -0.96 | -0.81 |

## Trials

Trials in this window, every evaluation counted: **3,508**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
