# r2_fc33_accruals_at_filing__gap01

Doubt test: the main where the 10-Q came with the release or a business day after it; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.81 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.79 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 19% / -8% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 3.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / 1.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.67 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.67 |
| residual Sharpe after momentum and reversal | 0.81 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.65 |
| rank IC x 100 | 0.18 | 0.18 |
| IC t-stat | 3.38 | 3.14 |
| P&L t-stat, gross, unsmoothed | 2.25 | 2.08 |
| Sharpe, gross, best-net half-life | 0.55 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.25 |
| best-net half-life | 20 | 40 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.76 | **0.81** | -0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.73 | 0.76 | -0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | -0.03 | -0.04 | -0.00 | -0.07 | -0.06 | 0.01 | -0.11 | -0.02 | 0.05 | 0.05 | 0.02 | 0.02 | -0.06 | 0.03 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.73 | -0.73% | 2.90% | 23.0% |
| 2 | -0.09 | 0.64 | -0.24% | 1.81% | 14.3% |
| 5 | 0.08 | 0.76 | 0.17% | 1.29% | 10.3% |
| 10 | 0.08 | 0.65 | 0.16% | 0.87% | 6.9% |
| 20 | 0.15 | 0.55 | 0.30% | 0.56% | 4.5% |
| 40 | 0.13 | 0.48 | 0.26% | 0.46% | 3.6% |
| 60 | 0.10 | 0.43 | 0.21% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 | 0.10 | 0.13 | 0.09 | 0.10 | 0.12 | 0.12 | 0.09 | 0.09 | 0.08 | 0.09 | 0.07 | 0.03 | 0.06 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.49 | 0.92 | 1.47 | 0.49 | 1.14 | 0.82 |
| 2013 | 0.40 | 2.19 | 1.37 | 2.09 | 0.65 | 2.16 | 1.69 |
| 2014 | 0.31 | 2.03 | 1.17 | 2.59 | 1.42 | -0.13 | -0.49 |
| 2015 | 0.05 | -0.93 | -1.72 | -1.06 | -2.11 | -1.37 | -1.80 |
| 2016 | 0.48 | 0.96 | 0.42 | 1.46 | 0.66 | 1.60 | 1.18 |
| 2017 | 0.25 | 1.65 | 0.96 | 2.07 | 1.00 | 2.23 | 1.83 |
| 2018 | 0.06 | 1.85 | 1.11 | 0.58 | -0.37 | 2.30 | 1.83 |
| 2019 | 0.06 | -0.29 | -1.14 | -0.19 | -1.15 | 0.10 | -0.41 |
| 2020 | -0.05 | -1.09 | -1.73 | -0.25 | -1.00 | -2.13 | -2.51 |
| 2021 | 0.26 | 0.68 | 0.03 | 0.35 | -0.75 | 0.55 | 0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.76

- Top 1% of name-days: 43% of the gross P&L (19% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.64% against 1.68%).
- Against the market: long side 1.00% a year (Sharpe 0.44), short side 0.67% (Sharpe 0.29; positive = its names lagged the market); long share 60%. Raw: long 6.92%, short -5.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.97% | 0.69 | 0.27 |
| mid | 35% | 0.59% | 0.38 | 0.28 |
| high | 7% | 0.12% | 0.10 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | -0.169% | -10.1% | 1769 |
| AZPN@2004-01-02 | AZPN | -0.158% | -9.4% | 1518 |
| STRP@2013-08-01 | STRP | 0.136% | 8.1% | 251 |
| GME@2004-01-02 | GME | -0.132% | -7.9% | 245 |
| RMTI@2004-01-02 | RMTI | -0.123% | -7.3% | 725 |
| CRUS@2004-01-02 | CRUS | 0.116% | 6.9% | 1798 |
| SCHN@2004-01-02 | SCHN | -0.113% | -6.7% | 1860 |
| FWLT@2005-06-03 |  | 0.105% | 6.3% | 391 |
| NVAX@2004-01-02 | NVAX | 0.105% | 6.3% | 669 |
| AXSM@2015-11-19 | AXSM | 0.103% | 6.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-13 | GME@2004-01-02 | GME | -0.01569 | 57.4% | -0.9006% | -5.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00590 | 151.2% | 0.8923% | 5.3% |  |
| 2013-04-09 | FSLR@2006-11-17 | FSLR | -0.01574 | 45.5% | -0.7164% | -4.3% |  |
| 2016-02-08 | APOL@2004-01-02 | APOL | 0.02517 | 24.0% | 0.6048% | 3.6% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | 0.01776 | 30.3% | 0.5377% | 3.2% |  |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00852 | -60.9% | 0.5187% | 3.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00495 | 99.8% | 0.4935% | 2.9% |  |
| 2020-07-24 | AIR@2004-01-02 | AIR | -0.06767 | -6.4% | 0.4364% | 2.6% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.01569 | 27.1% | -0.4252% | -2.5% |  |
| 2012-08-03 | FWLT@2005-06-03 | FWLT | 0.04734 | 8.9% | 0.4194% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 21% of the gross P&L (22% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 2.19% against 2.34%).
- Against the market: long side 0.85% a year (Sharpe 0.27), short side 1.49% (Sharpe 0.49; positive = its names lagged the market); long share 36%. Raw: long 6.34%, short -3.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 2.08% | 0.92 | 0.22 |
| mid | 11% | 0.25% | 0.12 | 0.23 |
| high | 0% | 0.01% | 0.00 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PVH@2004-01-02 | PVH | 0.206% | 8.8% | 51 |
| THLD@2005-02-04 | MTEM | 0.186% | 7.9% | 105 |
| TITN@2007-12-06 | TITN | 0.186% | 7.9% | 73 |
| LULU@2007-07-30 | LULU | -0.173% | -7.4% | 362 |
| AZPN@2004-01-02 | AZPN | -0.164% | -7.0% | 562 |
| CMTL@2004-01-02 | CMTL | 0.161% | 6.9% | 482 |
| XBIT@2015-04-15 | XBIT | -0.150% | -6.4% | 78 |
| WGO@2004-01-02 | WGO | 0.146% | 6.2% | 136 |
| CONN@2004-01-02 | CONN | -0.142% | -6.1% | 260 |
| BNGO@2018-09-21 | BNGO | -0.138% | -5.9% | 74 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.01424 | 81.1% | 1.1545% | 4.9% |  |
| 2021-04-05 | THLD@2005-02-04 | MTEM | -0.04050 | -23.6% | 0.9539% | 4.1% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | 0.03140 | 28.1% | 0.8834% | 3.8% |  |
| 2020-07-02 | HIBB@2004-01-02 | HIBB | -0.07354 | 10.6% | -0.7786% | -3.3% |  |
| 2020-12-22 | GME@2004-01-02 | GME | -0.03066 | 25.3% | -0.7759% | -3.3% |  |
| 2013-12-12 | AVII@2004-01-02 | SRPT | -0.04093 | 19.0% | -0.7758% | -3.3% |  |
| 2021-04-14 | MARA@2014-07-28 | MARA | -0.04896 | -15.7% | 0.7708% | 3.3% |  |
| 2021-04-07 | FIXX@2018-03-28 | FIXX | 0.03258 | -22.8% | -0.7426% | -3.2% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | 0.02241 | -32.6% | -0.7314% | -3.1% |  |
| 2019-06-25 | DMN@2004-01-02 | PYX | -0.02703 | 26.9% | -0.7266% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.05 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **80,558**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
