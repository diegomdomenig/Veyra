# r2_nw41_rumor_unconfirmed_fade__neg

Down-rumours faded upward: CAR(k-1, k) <= -2%, +|zr| on rows k+1 .. k+15, same exit, against every other name (variant e).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 399% / 26% / 246% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0040 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.14 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.03 |
| residual Sharpe after momentum and reversal | 0.37 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.06 |
| rank IC x 100 | 0.09 | 0.06 |
| IC t-stat | 0.49 | 0.39 |
| P&L t-stat, gross, unsmoothed | 0.20 | -0.08 |
| Sharpe, gross, best-net half-life | 0.33 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.37** | -0.11 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.06 | -0.07 | -0.05 | 0.22 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | 0.07 | -0.16 | 0.18 | 0.23 | -0.17 | 0.01 | -0.07 | -0.11 | 0.02 | 0.03 | -0.04 | 0.01 | -0.02 | 0.15 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.06 | -2.15% | 2.16% | 17.2% |
| 2 | -0.23 | 0.19 | -0.88% | 1.37% | 10.8% |
| 5 | -0.12 | 0.25 | -0.42% | 1.04% | 8.3% |
| 10 | -0.09 | 0.24 | -0.28% | 0.79% | 6.2% |
| 20 | -0.08 | 0.20 | -0.25% | 0.58% | 4.6% |
| 40 | 0.00 | 0.25 | 0.00% | 0.45% | 3.6% |
| 60 | 0.09 | 0.33 | 0.27% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.06 | 0.09 | 0.11 | 0.12 | 0.13 | 0.07 | 0.06 | 0.06 | 0.01 | 0.02 | 0.04 | -0.01 | 0.01 | -0.07 | -0.18 | -0.16 | -0.15 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.32 | 0.35 | 0.18 | -0.79 | -1.26 | 0.35 | 0.18 |
| 2013 | 0.71 | 1.61 | 1.34 | 0.76 | 0.10 | 1.61 | 1.34 |
| 2014 | -0.53 | -0.77 | -1.04 | 0.09 | -0.58 | -0.77 | -1.04 |
| 2015 | 0.10 | 0.05 | -0.24 | -1.66 | -2.32 | 0.05 | -0.24 |
| 2016 | 0.71 | -0.25 | -0.54 | 1.01 | 0.29 | -0.25 | -0.54 |
| 2017 | -0.34 | -0.76 | -1.03 | -0.75 | -1.55 | -0.76 | -1.03 |
| 2018 | -0.53 | 0.20 | -0.13 | 0.16 | -0.55 | 0.20 | -0.13 |
| 2019 | -0.78 | 1.21 | 0.90 | 0.86 | 0.17 | 1.21 | 0.90 |
| 2020 | -0.46 | 1.26 | 1.02 | 0.26 | -0.28 | 1.26 | 1.02 |
| 2021 | 0.72 | 0.27 | 0.11 | 0.64 | 0.24 | 0.27 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: 399% of the gross P&L (26% of the absolute contributions); top 10 names: 246%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.72% against 0.92%).
- Against the market: long side 0.40% a year (Sharpe 0.13), short side 0.55% (Sharpe 0.33; positive = its names lagged the market); long share 42%. Raw: long 8.24%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 119% | 1.10% | 0.86 | 0.19 |
| mid | -89% | -0.82% | -0.44 | 0.25 |
| high | 69% | 0.64% | 0.25 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.685% | 74.2% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.325% | 35.2% | 2517 |
| FB@2012-05-18 | FB | 0.295% | 31.9% | 2162 |
| GME@2004-01-02 | GME | 0.262% | 28.4% | 2285 |
| INHX@2004-06-04 |  | 0.262% | 28.4% | 40 |
| MOXC@2016-11-15 | MOXC | -0.239% | -25.9% | 85 |
| NFLX@2004-01-02 | NFLX | 0.239% | 25.8% | 2517 |
| AMZN@2004-01-02 | AMZN | 0.186% | 20.1% | 2517 |
| AVII@2004-01-02 | SRPT | 0.130% | 14.0% | 2328 |
| FCEL@2004-01-02 | FCEL | 0.128% | 13.9% | 273 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01856 | 140.1% | 2.6003% | 28.2% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02821 | -35.6% | -1.0053% | -10.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01892 | 47.2% | 0.8920% | 9.7% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.02802 | -24.7% | -0.6928% | -7.5% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.01889 | 36.0% | 0.6808% | 7.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00496 | 134.8% | 0.6689% | 7.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00634 | 103.9% | 0.6585% | 7.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00676 | -92.8% | -0.6270% | -6.8% | yes |
| 2013-07-25 | FB@2012-05-18 | FB | 0.02083 | 29.6% | 0.6166% | 6.7% |  |
| 2021-08-09 | MOXC@2016-11-15 | MOXC | 0.02752 | -20.8% | -0.5721% | -6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: 1552% of the gross P&L (43% of the absolute contributions); top 10 names: 796%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.42% against 0.26%).
- Against the market: long side -0.48% a year (Sharpe -0.11), short side 0.75% (Sharpe 0.39; positive = its names lagged the market); long share -175%. Raw: long 7.35%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 238% | 0.62% | 0.35 | 0.19 |
| mid | -73% | -0.19% | -0.08 | 0.24 |
| high | -64% | -0.17% | -0.05 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.822% | 317.5% | 2516 |
| GME@2004-01-02 | GME | 0.818% | 316.1% | 2284 |
| MOXC@2016-11-15 | MOXC | -0.334% | -129.0% | 85 |
| FB@2012-05-18 | FB | 0.286% | 110.6% | 2162 |
| RIMM@2004-01-02 | BB | -0.261% | -100.8% | 2306 |
| INHX@2004-06-04 |  | 0.251% | 97.0% | 40 |
| HLF@2004-12-16 | HLF | 0.236% | 91.3% | 2516 |
| AAPL@2004-01-02 | AAPL | 0.228% | 87.9% | 2516 |
| SINA@2004-01-02 |  | 0.202% | 78.2% | 2326 |
| VRX@2004-01-02 | BHC | -0.189% | -73.0% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01839 | 140.1% | 2.5775% | 99.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.01275 | 134.8% | 1.7196% | 66.5% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.04283 | -35.6% | -1.5265% | -59.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01701 | 74.6% | 1.2691% | 49.1% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | 0.02725 | 45.4% | 1.2362% | 47.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01283 | 92.7% | 1.1893% | 46.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01163 | 99.8% | 1.1610% | 44.9% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.04294 | -24.7% | -1.0618% | -41.1% |  |
| 2021-06-03 | WKHS@2016-01-07 | WKHS | 0.03708 | 28.2% | 1.0460% | 40.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00959 | 103.9% | 0.9965% | 38.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.44 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **79,375**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
