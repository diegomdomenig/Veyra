# r2_fc33_accruals_at_filing__s4

One-year seasonal adjustment: -(acc - acc[4]), held 20 sessions; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.78 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.79 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 14% / -10% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.18 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -0.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.67 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.71 | 0.57 |
| residual Sharpe after momentum and reversal | 0.78 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.72 |
| rank IC x 100 | 0.20 | 0.19 |
| IC t-stat | 4.18 | 3.96 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.81 |
| Sharpe, gross, best-net half-life | 0.68 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.73 | **0.78** | -0.03 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.71 | 0.73 | -0.05 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | 0.01 | -0.04 | 0.01 | -0.05 | -0.09 | -0.01 | -0.09 | -0.05 | 0.09 | 0.06 | -0.02 | 0.01 | -0.07 | 0.03 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.71 | -1.86% | 3.52% | 27.9% |
| 2 | -0.61 | 0.40 | -1.42% | 2.10% | 16.6% |
| 5 | -0.66 | 0.28 | -1.09% | 1.31% | 10.4% |
| 10 | -0.40 | 0.46 | -0.50% | 0.82% | 6.5% |
| 20 | -0.08 | 0.61 | -0.10% | 0.59% | 4.7% |
| 40 | 0.15 | 0.73 | 0.20% | 0.50% | 3.9% |
| 60 | 0.17 | 0.68 | 0.23% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.12 | 0.10 | 0.08 | 0.08 | 0.10 | 0.10 | 0.11 | 0.11 | 0.11 | 0.08 | 0.09 | 0.08 | 0.06 | 0.07 | 0.10 | 0.07 | 0.07 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.70 | 0.08 | -0.03 | -1.44 | 0.70 | 0.14 |
| 2013 | 0.35 | 1.80 | 1.03 | 1.53 | -0.38 | 1.87 | 1.18 |
| 2014 | 0.17 | 0.92 | 0.30 | 0.07 | -1.62 | 0.67 | 0.13 |
| 2015 | 0.07 | -0.10 | -0.73 | -0.35 | -1.84 | -0.23 | -0.78 |
| 2016 | 0.35 | 2.21 | 1.54 | 0.48 | -0.96 | 2.54 | 1.94 |
| 2017 | 0.30 | 0.96 | 0.41 | 1.66 | 0.18 | 0.97 | 0.48 |
| 2018 | 0.05 | 2.16 | 1.53 | 0.70 | -0.79 | 1.88 | 1.31 |
| 2019 | 0.40 | 2.12 | 1.46 | 1.86 | 0.39 | 2.05 | 1.47 |
| 2020 | 0.17 | -2.65 | -3.09 | 0.91 | -0.13 | -2.75 | -3.15 |
| 2021 | 0.11 | 1.55 | 1.08 | 0.40 | -0.79 | 1.51 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.73

- Top 1% of name-days: 24% of the gross P&L (14% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 0.96% against 0.95%).
- Against the market: long side 0.94% a year (Sharpe 0.77), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.81%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.46% | 0.55 | 0.33 |
| mid | 33% | 0.31% | 0.36 | 0.34 |
| high | 19% | 0.18% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.103% | -10.9% | 2259 |
| NVAX@2004-01-02 | NVAX | 0.101% | 10.7% | 925 |
| CODX@2017-07-12 | CODX | -0.054% | -5.8% | 442 |
| PBYI@2012-10-19 | PBYI | 0.053% | 5.6% | 1910 |
| MWK@2019-06-12 | ATER | -0.048% | -5.0% | 169 |
| FLGT@2016-09-29 | FLGT | -0.042% | -4.5% | 442 |
| GMCR@2004-01-02 |  | 0.042% | 4.5% | 1068 |
| RCPT@2013-05-09 |  | -0.041% | -4.3% | 329 |
| PACB@2010-10-27 | PACB | -0.040% | -4.3% | 879 |
| IMGN@2004-01-02 | IMGN | 0.040% | 4.2% | 1294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00166 | 295.4% | 0.4907% | 5.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00387 | 85.8% | 0.3319% | 3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00229 | 134.8% | -0.3082% | -3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00210 | 145.0% | -0.3046% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00132 | 172.2% | 0.2275% | 2.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00252 | 87.3% | -0.2201% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00127 | 168.1% | 0.2134% | 2.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00228 | 92.7% | -0.2113% | -2.2% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | -0.00428 | -48.6% | 0.2078% | 2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00088 | 230.9% | -0.2036% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: -8% of the gross P&L (23% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.88% against 1.91%).
- Against the market: long side 0.22% a year (Sharpe 0.08), short side 1.67% (Sharpe 0.62; positive = its names lagged the market); long share 12%. Raw: long 8.16%, short -6.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 1.49% | 0.82 | 0.31 |
| mid | -9% | -0.17% | -0.09 | 0.32 |
| high | 31% | 0.58% | 0.35 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.198% | -10.4% | 792 |
| SFIX@2017-11-17 | SFIX | 0.193% | 10.1% | 255 |
| GCO@2004-01-02 | GCO | -0.167% | -8.8% | 780 |
| DOMO@2018-06-29 | DOMO | 0.160% | 8.4% | 173 |
| PAY@2005-04-29 | PAY | 0.142% | 7.4% | 520 |
| RH@2012-11-02 | RH | 0.129% | 6.8% | 612 |
| PLCE@2004-01-02 | PLCE | -0.127% | -6.7% | 797 |
| PDCO@2004-01-02 | PDCO | 0.114% | 6.0% | 776 |
| JOYG@2004-01-02 | JOY | -0.112% | -5.9% | 435 |
| THO@2004-01-02 | THO | -0.110% | -5.8% | 790 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00554 | 151.2% | 0.8379% | 4.4% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01214 | 55.5% | -0.6734% | -3.5% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | -0.02947 | -20.7% | 0.6091% | 3.2% |  |
| 2021-01-28 | CVM@2004-01-02 | CVM | 0.02718 | -22.4% | -0.6088% | -3.2% |  |
| 2015-10-09 | SMCI@2007-03-29 | SMCI | -0.03808 | -15.5% | 0.5888% | 3.1% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.02253 | 24.8% | 0.5590% | 2.9% |  |
| 2020-06-30 | CTRN@2005-05-18 | CTRN | 0.01903 | 27.1% | 0.5154% | 2.7% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | -0.02511 | -19.2% | 0.4834% | 2.5% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | -0.02355 | 20.1% | -0.4722% | -2.5% |  |
| 2020-04-22 | BE@2018-07-25 | BE | 0.02674 | 17.4% | 0.4660% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.07 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **80,824**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
