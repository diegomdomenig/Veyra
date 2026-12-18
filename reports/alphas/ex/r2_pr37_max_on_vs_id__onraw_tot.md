# r2_pr37_max_on_vs_id__onraw_tot

Minus overnight MAX over the total 63-session std (the SMAX scale).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.35 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.39 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 13% / -39% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.78 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / 0.34% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.48.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.11 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.11 |
| residual Sharpe after momentum and reversal | 0.35 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.05 |
| rank IC x 100 | 0.07 | -0.31 |
| IC t-stat | 0.78 | -2.42 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.36 |
| Sharpe, gross, best-net half-life | 0.14 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.34 |
| best-net half-life | 60 | 10 |
| style R² | 0.24 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.35 | **0.35** | -0.05 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.30 | 0.25 | -0.04 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.13 | -0.19 | -0.01 | 0.06 | -0.11 | -0.29 | 0.06 | 0.11 | -0.08 | -0.00 | -0.07 | -0.00 | -0.02 | 0.05 | 0.24 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.30 | -2.02% | 2.30% | 18.3% |
| 2 | -0.56 | 0.35 | -1.00% | 1.37% | 10.9% |
| 5 | -0.38 | 0.34 | -0.70% | 1.08% | 8.6% |
| 10 | -0.29 | 0.29 | -0.56% | 0.88% | 7.0% |
| 20 | -0.27 | 0.19 | -0.55% | 0.69% | 5.5% |
| 40 | -0.22 | 0.14 | -0.48% | 0.53% | 4.2% |
| 60 | -0.18 | 0.14 | -0.40% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.03 | 0.05 | 0.06 | 0.06 | 0.05 | 0.08 | 0.06 | 0.01 | 0.01 | -0.01 | -0.02 | -0.04 | -0.05 | -0.04 | -0.03 | -0.07 | -0.09 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.61 | 0.27 | 1.63 | -0.54 | 1.65 | 1.21 |
| 2013 | 0.01 | 0.16 | -1.27 | 0.04 | -2.24 | 0.61 | 0.14 |
| 2014 | 0.21 | 1.83 | 0.52 | 1.68 | -0.42 | 1.84 | 1.44 |
| 2015 | -0.22 | -0.59 | -1.87 | -0.71 | -2.70 | -0.57 | -0.97 |
| 2016 | -0.03 | 0.24 | -0.73 | 0.24 | -1.32 | 0.58 | 0.27 |
| 2017 | 0.08 | -0.45 | -1.71 | -0.31 | -2.29 | -0.49 | -0.85 |
| 2018 | 0.28 | 2.43 | 1.28 | 2.22 | 0.37 | 2.16 | 1.81 |
| 2019 | -0.23 | -0.52 | -1.58 | -0.97 | -2.66 | -0.64 | -1.02 |
| 2020 | 0.88 | 1.06 | 0.55 | 1.38 | 0.59 | -0.14 | -0.37 |
| 2021 | -0.61 | -1.34 | -1.97 | -1.55 | -2.55 | -1.83 | -2.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.35

- Top 1% of name-days: -30% of the gross P&L (13% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.68% against 0.62%).
- Against the market: long side 0.26% a year (Sharpe 0.24), short side 0.40% (Sharpe 0.35; positive = its names lagged the market); long share 39%. Raw: long 8.09%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.24% | 0.25 | 0.33 |
| mid | 69% | 0.43% | 0.45 | 0.34 |
| high | -7% | -0.04% | -0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.076% | -12.3% | 2285 |
| STMP@2004-01-02 |  | 0.047% | 7.5% | 2473 |
| NVAX@2004-01-02 | NVAX | -0.042% | -6.7% | 985 |
| MARA@2014-07-28 | MARA | -0.034% | -5.6% | 251 |
| MRNA@2018-12-07 | MRNA | -0.034% | -5.5% | 525 |
| SAGE@2014-07-18 | SAGE | -0.034% | -5.4% | 1638 |
| TDSC@2004-01-02 | DDD | -0.033% | -5.3% | 2434 |
| NVTL@2004-01-02 | INSG | -0.033% | -5.3% | 483 |
| TLRY@2018-07-19 | TLRY | -0.032% | -5.2% | 588 |
| SDRL@2010-04-15 | SDRL | 0.030% | 4.8% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00165 | 193.5% | -0.3195% | -5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.1997% | 3.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00132 | 134.8% | -0.1780% | -2.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00207 | -81.2% | 0.1677% | 2.7% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00091 | 172.2% | -0.1569% | -2.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00244 | -62.9% | 0.1533% | 2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00127 | 112.4% | -0.1428% | -2.3% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00195 | -68.8% | 0.1338% | 2.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00156 | 84.2% | -0.1309% | -2.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00138 | 92.7% | -0.1284% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -90% of the gross P&L (13% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.61% against 0.53%).
- Against the market: long side 0.23% a year (Sharpe 0.21), short side 0.34% (Sharpe 0.30; positive = its names lagged the market); long share 40%. Raw: long 8.06%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.20% | 0.21 | 0.33 |
| mid | 70% | 0.37% | 0.39 | 0.34 |
| high | -8% | -0.04% | -0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -13.5% | 2285 |
| STMP@2004-01-02 |  | 0.048% | 9.2% | 2469 |
| SAGE@2014-07-18 | SAGE | -0.038% | -7.2% | 1638 |
| OSTK@2004-01-02 | OSTK | -0.036% | -6.9% | 2181 |
| TDSC@2004-01-02 | DDD | -0.036% | -6.8% | 2434 |
| NVAX@2004-01-02 | NVAX | -0.034% | -6.5% | 985 |
| TLRY@2018-07-19 | TLRY | -0.034% | -6.5% | 588 |
| PCG@2004-01-02 | PCG | -0.032% | -6.1% | 2517 |
| MARA@2014-07-28 | MARA | -0.031% | -6.0% | 251 |
| ANGI@2011-11-17 | ANGI | -0.031% | -5.9% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00160 | 193.5% | -0.3094% | -5.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00220 | -81.2% | 0.1787% | 3.4% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1742% | 3.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00137 | 112.4% | -0.1539% | -2.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00177 | 85.8% | -0.1521% | -2.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00200 | 74.6% | -0.1491% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00110 | 134.8% | -0.1481% | -2.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00229 | -62.9% | 0.1439% | 2.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00144 | 95.2% | -0.1368% | -2.6% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00187 | -68.8% | 0.1288% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.03 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **19,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
