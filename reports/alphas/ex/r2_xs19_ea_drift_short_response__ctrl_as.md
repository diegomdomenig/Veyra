# r2_xs19_ea_drift_short_response__ctrl_as

Control: the plain short response, -rk(AS) on release names from a+3 (AS over a .. a+2), decayed over 30 sessions (no surprise).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.36** |
| Sharpe, gross, unsmoothed | -0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.47 / -0.72 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.30 / -0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 184% / 13% / 13% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0013 / -1.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.40 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.36 | -0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.70 | -0.73 |
| residual Sharpe after momentum and reversal | -0.47 | -0.41 |
| Sharpe, gross, returns clipped at ±30% | -0.30 | -0.32 |
| rank IC x 100 | -0.05 | -0.12 |
| IC t-stat | -1.15 | -2.78 |
| P&L t-stat, gross, unsmoothed | -2.27 | -2.31 |
| Sharpe, gross, best-net half-life | -0.36 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.84 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.36 | **-0.47** | 0.07 | 0.00 | 0.06 |
| unsmoothed (h0) | -0.70 | -0.72 | 0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | -0.14 | -0.05 | 0.08 | -0.10 | 0.18 | -0.03 | -0.02 | 0.19 | -0.06 | -0.04 | 0.06 | 0.02 | 0.04 | 0.14 | -1.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.31 | -0.70 | -4.15% | 2.65% | 21.0% |
| 2 | -1.70 | -0.49 | -2.73% | 1.70% | 13.5% |
| 5 | -1.53 | -0.47 | -2.01% | 1.14% | 9.0% |
| 10 | -1.47 | -0.59 | -1.69% | 0.76% | 6.0% |
| 20 | -1.27 | -0.55 | -1.44% | 0.56% | 4.4% |
| 40 | -1.02 | -0.42 | -1.20% | 0.46% | 3.6% |
| 60 | -0.91 | -0.36 | -1.10% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.05 | -0.05 | -0.06 | -0.03 | 0.00 | 0.00 | 0.01 | 0.03 | 0.03 | -0.01 | -0.02 | 0.00 | 0.00 | 0.01 | 0.02 | 0.00 | 0.01 | 0.03 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.06 | -0.55 | -1.25 | -2.94 | 0.06 | -0.55 |
| 2013 | 0.15 | 1.09 | 0.35 | -0.15 | -2.08 | 1.09 | 0.35 |
| 2014 | 0.28 | -0.78 | -1.35 | 0.81 | -1.07 | -0.78 | -1.35 |
| 2015 | -0.08 | -0.33 | -0.97 | -1.30 | -3.06 | -0.33 | -0.97 |
| 2016 | -0.03 | -0.14 | -0.70 | 0.15 | -1.64 | -0.14 | -0.70 |
| 2017 | -0.15 | -0.63 | -1.25 | -2.20 | -4.05 | -0.63 | -1.25 |
| 2018 | -0.21 | 0.03 | -0.58 | -0.23 | -1.80 | 0.03 | -0.58 |
| 2019 | -0.15 | -0.75 | -1.26 | -0.98 | -2.61 | -0.75 | -1.26 |
| 2020 | -0.19 | -2.00 | -2.44 | -1.41 | -2.62 | -2.00 | -2.44 |
| 2021 | 0.00 | 0.78 | 0.31 | -0.21 | -1.58 | 0.78 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.36

- Top 1% of name-days: 184% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.35% against -0.43%).
- Against the market: long side 0.21% a year (Sharpe 0.24), short side -0.63% (Sharpe -0.71; positive = its names lagged the market); long share -48%. Raw: long 8.07%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | -0.18% | -0.23 | 0.33 |
| mid | 99% | -0.43% | -0.56 | 0.34 |
| high | -39% | 0.17% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.122% | -28.1% | 2256 |
| NVAX@2004-01-02 | NVAX | 0.061% | -14.2% | 916 |
| PBYI@2012-10-19 | PBYI | -0.047% | 10.9% | 1907 |
| IPOA@2017-09-29 | SPCE | -0.044% | 10.2% | 534 |
| ACMR@2017-11-03 | ACMR | -0.041% | 9.5% | 448 |
| CLVS@2011-11-16 | CLVS | 0.037% | -8.6% | 1888 |
| TSE@2014-06-12 | TSE | -0.037% | 8.5% | 1466 |
| SPLK@2012-04-19 | SPLK | -0.037% | 8.5% | 2160 |
| ZGNX@2010-11-23 | ZGNX | -0.036% | 8.3% | 1543 |
| SGRY@2015-10-01 | SGRY | -0.034% | 7.8% | 458 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00290 | 134.8% | 0.3908% | -9.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00121 | 295.4% | -0.3578% | 8.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00293 | 92.7% | 0.2712% | -6.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00286 | 87.3% | 0.2500% | -5.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00134 | 172.2% | -0.2316% | 5.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00216 | 103.9% | 0.2242% | -5.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00292 | 72.7% | -0.2125% | 4.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00120 | 170.8% | -0.2047% | 4.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00283 | 67.9% | 0.1919% | -4.4% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.00404 | 42.9% | 0.1735% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.70

- Top 1% of name-days: 51% of the gross P&L (20% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe -0.66 (return a year -1.16% against -1.25%).
- Against the market: long side -0.41% a year (Sharpe -0.21), short side -0.86% (Sharpe -0.42; positive = its names lagged the market); long share 32%. Raw: long 7.47%, short -8.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | -0.58% | -0.48 | 0.32 |
| mid | 16% | -0.21% | -0.16 | 0.32 |
| high | 37% | -0.46% | -0.39 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RECN@2004-01-02 | RGP | -0.220% | 17.6% | 1110 |
| GME@2004-01-02 | GME | 0.172% | -13.7% | 976 |
| BBBY@2004-01-02 | BBBY | -0.115% | 9.2% | 932 |
| KMX@2004-01-02 | KMX | -0.105% | 8.4% | 1153 |
| FNSR@2004-01-02 |  | 0.092% | -7.3% | 855 |
| TIBX@2004-01-02 | TIBX | -0.080% | 6.4% | 358 |
| WOR@2004-01-02 | WOR | -0.080% | 6.4% | 1203 |
| BKS@2004-01-02 | BKS | 0.078% | -6.2% | 755 |
| NX@2008-04-24 | NX | 0.072% | -5.8% | 1104 |
| CTAS@2004-01-02 | CTAS | -0.072% | 5.8% | 1154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-13 | GME@2004-01-02 | GME | 0.01050 | 57.4% | 0.6025% | -4.8% |  |
| 2016-10-18 | RECN@2004-01-02 | RECN | -0.03654 | 11.7% | -0.4280% | 3.4% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.01837 | -19.2% | 0.3535% | -2.8% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.01611 | 21.6% | -0.3477% | 2.8% |  |
| 2012-01-18 | APOL@2004-01-02 | APOL | 0.05233 | -6.4% | -0.3328% | 2.7% |  |
| 2021-04-23 | ENRJ@2014-06-17 | UAVS | -0.01768 | 18.4% | -0.3248% | 2.6% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | 0.02348 | -13.8% | -0.3235% | 2.6% |  |
| 2021-04-21 | ENRJ@2014-06-17 | UAVS | -0.02131 | 14.9% | -0.3181% | 2.5% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01145 | 27.8% | -0.3180% | 2.5% |  |
| 2017-07-20 | SHLM@2004-01-02 | SHLM | 0.01769 | -16.7% | -0.2958% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.06 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **33,966**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
