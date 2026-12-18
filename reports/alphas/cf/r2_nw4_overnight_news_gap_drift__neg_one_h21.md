# r2_nw4_overnight_news_gap_drift__neg_one_h21

As __neg_h21 with -1 on every event (the gap's size ignored).

Family NW, catalogue idea NW4; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.22** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.21 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.95 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 19% / 53% |
| rank IC (1 session ahead), mean | -0.0052 |
| IC information ratio, annualised | -0.86 |
| IC t-stat (Newey-West, 10 lags) | -1.20 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.84 |
| Sharpe, net, traded one session later | 0.77 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 1.63% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / 2.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.22 | 1.35 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.50 | 0.63 |
| residual Sharpe after momentum and reversal | 1.21 | 1.55 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 1.15 |
| rank IC x 100 | -0.52 | -0.63 |
| IC t-stat | -1.20 | -1.74 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.82 |
| Sharpe, gross, best-net half-life | 1.22 | 1.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.84 | 1.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.19 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.22 | **1.21** | 0.11 | 0.01 | 0.09 |
| unsmoothed (h0) | 0.50 | 0.50 | 0.04 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.14 | -0.21 | 0.06 | -0.10 | -0.19 | 0.25 | 0.03 | 0.01 | 0.20 | -0.09 | -0.03 | 0.25 | 0.04 | 0.08 | 0.19 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.50 | -0.41% | 1.73% | 13.7% |
| 2 | -0.19 | 0.31 | -0.56% | 1.20% | 9.6% |
| 5 | 0.18 | 0.66 | 0.47% | 0.99% | 7.9% |
| 10 | 0.53 | 0.99 | 1.21% | 0.80% | 6.4% |
| 20 | 0.65 | 1.07 | 1.35% | 0.62% | 4.9% |
| 40 | 0.84 | 1.22 | 1.63% | 0.49% | 3.9% |
| 60 | 0.81 | 1.17 | 1.54% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.52 | -0.35 | -0.32 | -0.27 | -0.32 | -0.36 | -0.41 | -0.33 | -0.44 | -0.35 | -0.10 | -0.15 | 0.01 | 0.21 | 0.15 | 0.04 | 0.08 | 0.02 | -0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.61 | -0.06 | -0.41 | 0.37 | -0.23 | -0.06 | -0.41 |
| 2023 | -0.43 | 2.80 | 2.38 | 0.65 | -0.02 | 2.80 | 2.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.22

- Top 1% of name-days: 22% of the gross P&L (19% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.72% against 2.37%).
- Against the market: long side 0.02% a year (Sharpe 0.02), short side 2.35% (Sharpe 1.06; positive = its names lagged the market); long share 1%. Raw: long 0.91%, short 1.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.37% | 0.35 | 0.27 |
| mid | 118% | 2.80% | 2.13 | 0.33 |
| high | -34% | -0.80% | -0.69 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRC@2010-12-09 |  | 0.516% | 21.8% | 333 |
| NAKD@2015-12-18 | CENN | 0.368% | 15.5% | 20 |
| TGTX@2013-05-30 | TGTX | 0.319% | 13.5% | 416 |
| SMCI@2007-03-29 | SMCI | -0.223% | -9.4% | 376 |
| TPTX@2019-04-17 |  | -0.216% | -9.1% | 168 |
| PTIE@2004-01-02 | SAVA | -0.206% | -8.7% | 501 |
| TTOO@2014-08-07 | TTOO | 0.192% | 8.1% | 21 |
| SI@2019-11-07 | SI | 0.175% | 7.4% | 314 |
| VTYX@2021-10-21 | VTYX | 0.170% | 7.2% | 230 |
| APLD@2022-04-13 | APLD | 0.170% | 7.2% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00344 | 118.4% | -0.4077% | -8.7% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00299 | 81.7% | -0.2442% | -5.2% |  |
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00302 | -80.6% | 0.2438% | 5.2% | yes |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00085 | 268.1% | 0.2289% | 4.9% |  |
| 2023-04-25 | FRC@2010-12-09 | FRC | -0.00454 | -49.4% | 0.2244% | 4.8% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00086 | 259.7% | 0.2223% | 4.7% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00317 | -61.8% | 0.1959% | 4.2% |  |
| 2023-07-25 | APLD@2022-04-13 | APLD | -0.01176 | 16.6% | -0.1956% | -4.2% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00097 | 198.9% | 0.1920% | 4.1% |  |
| 2023-04-28 | FRC@2010-12-09 | FRC | -0.00435 | -43.3% | 0.1884% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 155% of the gross P&L (37% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.91% against 1.57%).
- Against the market: long side -0.70% a year (Sharpe -0.39), short side 2.24% (Sharpe 0.62; positive = its names lagged the market); long share -46%. Raw: long 0.18%, short 1.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.23% | 0.12 | 0.28 |
| mid | 118% | 1.85% | 0.98 | 0.33 |
| high | -33% | -0.52% | -0.28 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 |  | -0.637% | -40.6% | 231 |
| VTYX@2021-10-21 | VTYX | 0.548% | 35.0% | 230 |
| BBBY@2004-01-02 | BBBY | 0.482% | 30.7% | 190 |
| SI@2019-11-07 | SI | 0.438% | 27.9% | 314 |
| FCBP@2004-01-02 |  | -0.433% | -27.6% | 501 |
| FRC@2010-12-09 |  | 0.410% | 26.1% | 333 |
| U@2020-09-18 | U | -0.407% | -26.0% | 501 |
| SMCI@2007-03-29 | SMCI | -0.405% | -25.8% | 376 |
| PTIE@2004-01-02 | SAVA | -0.369% | -23.5% | 501 |
| PACB@2010-10-27 | PACB | 0.336% | 21.4% | 458 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-07 | VTYX@2021-10-21 | VTYX | -0.00903 | -80.6% | 0.7283% | 23.4% | yes |
| 2023-08-28 | HE@2004-01-02 | HE | -0.01384 | 44.6% | -0.6175% | -19.8% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.00902 | -55.0% | 0.4963% | 15.9% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | -0.00845 | -55.0% | 0.4650% | 14.9% |  |
| 2022-08-23 | AERI@2013-10-25 | AERI | -0.01136 | 36.0% | -0.4086% | -13.1% |  |
| 2022-08-19 | BBBY@2004-01-02 | BBBY | -0.00876 | -40.5% | 0.3552% | 11.4% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00666 | 52.2% | -0.3479% | -11.2% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | -0.00862 | 39.9% | -0.3437% | -11.0% |  |
| 2022-08-17 | PTIE@2004-01-02 | SAVA | -0.01258 | 27.3% | -0.3430% | -11.0% |  |
| 2022-11-03 | AUPH@2014-09-02 | AUPH | -0.00972 | -31.9% | 0.3104% | 10.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.75 | -0.87 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **3,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
