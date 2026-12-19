# r2_nw39_channel_reaction_drift__noern

Composite with every group outside earnings days (ERNX), not only guidance.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 25% / 9% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.46% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.06 | 0.03 |
| residual Sharpe after momentum and reversal | 0.32 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.48 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.84 | 1.43 |
| P&L t-stat, gross, unsmoothed | -0.19 | 0.08 |
| Sharpe, gross, best-net half-life | 0.42 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.32** | 0.18 | -0.00 | 0.10 |
| unsmoothed (h0) | -0.06 | 0.07 | 0.08 | -0.32 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | -0.02 | 0.12 | -0.01 | -0.02 | 0.05 | 0.30 | -0.01 | 0.12 | 0.03 | -0.16 | -0.12 | -0.17 | -0.06 | 0.12 | 0.12 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | -0.06 | -6.53% | 5.91% | 46.9% |
| 2 | -0.77 | -0.06 | -3.86% | 3.32% | 26.3% |
| 5 | -0.62 | -0.01 | -2.45% | 2.17% | 17.2% |
| 10 | -0.47 | 0.05 | -1.53% | 1.45% | 11.5% |
| 20 | -0.24 | 0.20 | -0.66% | 0.96% | 7.6% |
| 40 | 0.02 | 0.38 | 0.06% | 0.68% | 5.4% |
| 60 | 0.09 | 0.42 | 0.24% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | 0.08 | 0.05 | 0.06 | 0.05 | 0.09 | 0.06 | 0.05 | 0.06 | 0.07 | 0.10 | 0.09 | 0.11 | 0.10 | 0.06 | 0.08 | 0.09 | 0.11 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.29 | 0.87 | -0.79 | -2.13 | 1.29 | 0.87 |
| 2013 | 0.16 | 0.93 | 0.47 | 0.28 | -1.23 | 0.93 | 0.47 |
| 2014 | -0.12 | -0.69 | -1.06 | -1.45 | -3.17 | -0.69 | -1.06 |
| 2015 | 0.08 | 0.07 | -0.31 | -0.88 | -2.04 | 0.07 | -0.31 |
| 2016 | 0.12 | -1.34 | -1.76 | -0.70 | -1.68 | -1.34 | -1.76 |
| 2017 | 0.19 | 3.42 | 3.08 | 1.11 | 0.02 | 3.42 | 3.08 |
| 2018 | -0.28 | -0.20 | -0.54 | -1.36 | -2.34 | -0.20 | -0.54 |
| 2019 | 0.19 | 1.09 | 0.74 | 0.76 | -0.11 | 1.09 | 0.74 |
| 2020 | 0.32 | 0.08 | -0.17 | 1.44 | 0.72 | 0.08 | -0.17 |
| 2021 | -0.35 | 0.12 | -0.14 | -0.34 | -1.05 | 0.12 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -2% of the gross P&L (25% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.07% against 1.07%).
- Against the market: long side 0.58% a year (Sharpe 0.20), short side 0.46% (Sharpe 0.19; positive = its names lagged the market); long share 56%. Raw: long 8.46%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.51% | 0.39 | 0.26 |
| mid | 64% | 0.69% | 0.43 | 0.32 |
| high | -11% | -0.12% | -0.08 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOXC@2016-11-15 | MOXC | -0.167% | -15.5% | 85 |
| PBYI@2012-10-19 | PBYI | -0.163% | -15.2% | 1847 |
| PRTA@2012-12-21 | PRTA | 0.119% | 11.1% | 1893 |
| TSLA@2010-06-29 | TSLA | -0.119% | -11.0% | 2517 |
| IMMU@2004-01-02 |  | 0.117% | 10.9% | 926 |
| BYND@2019-05-02 | BYND | 0.106% | 9.9% | 421 |
| DVAX@2004-02-19 | DVAX | 0.106% | 9.9% | 967 |
| SGMO@2004-01-02 | SGMO | 0.100% | 9.3% | 1805 |
| MRNA@2018-12-07 | MRNA | -0.098% | -9.1% | 489 |
| VUZI@2015-01-28 | VUZI | 0.096% | 9.0% | 209 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00525 | 295.4% | -1.5506% | -14.5% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.02994 | 26.0% | 0.7788% | 7.3% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02059 | -35.6% | -0.7339% | -6.8% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.01010 | 64.4% | 0.6502% | 6.1% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.05300 | 11.2% | 0.5924% | 5.5% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.02041 | 27.4% | 0.5590% | 5.2% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.02232 | -24.7% | -0.5519% | -5.1% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.03267 | -16.8% | 0.5477% | 5.1% |  |
| 2016-11-03 | GBT@2015-08-12 | GBT | 0.03655 | -14.2% | -0.5178% | -4.8% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | 0.01072 | 46.2% | 0.4950% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 727% of the gross P&L (17% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.43% against -0.37%).
- Against the market: long side -1.29% a year (Sharpe -0.24), short side 0.90% (Sharpe 0.17; positive = its names lagged the market); long share 332%. Raw: long 6.60%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -598% | 2.22% | 0.64 | 0.22 |
| mid | -39% | 0.14% | 0.03 | 0.30 |
| high | 737% | -2.73% | -0.78 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.697% | -188.1% | 96 |
| CCXI@2012-02-08 | CCXI | 0.468% | -126.2% | 59 |
| AVII@2004-01-02 | SRPT | -0.450% | 121.5% | 647 |
| PTIE@2004-01-02 | SAVA | -0.359% | 96.8% | 60 |
| MMR@2004-01-02 | MMR | -0.254% | 68.5% | 40 |
| ITEK@2015-02-18 | RCKT | 0.229% | -61.9% | 112 |
| SLDB@2018-01-26 | SLDB | -0.224% | 60.3% | 20 |
| LJPC@2004-01-02 | LJPC | -0.219% | 59.0% | 89 |
| RVNC@2014-02-06 | RVNC | -0.216% | 58.3% | 222 |
| TSLA@2010-06-29 | TSLA | 0.214% | -57.8% | 1735 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.05932 | 57.0% | 3.3811% | -91.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.04655 | -61.9% | 2.8836% | -77.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.03260 | 87.0% | -2.8362% | 76.6% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.02589 | 83.4% | 2.1586% | -58.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.02067 | 96.0% | 1.9840% | -53.6% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02619 | 73.9% | -1.9345% | 52.3% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.03221 | 48.9% | 1.5749% | -42.5% |  |
| 2019-11-18 | I@2013-04-18 | I | 0.03871 | -40.1% | -1.5532% | 42.0% |  |
| 2020-11-09 | BIIB@2004-01-02 | BIIB | 0.05472 | -28.2% | -1.5412% | 41.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01244 | 121.7% | 1.5139% | -40.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.01 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **76,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
