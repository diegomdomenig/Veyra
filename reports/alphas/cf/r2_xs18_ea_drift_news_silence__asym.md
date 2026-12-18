# r2_xs18_ea_drift_news_silence__asym

Diagnosis-driven: covered releases with S > 0 and silent releases with S < 0 only (the subsets that drifted), no multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.09 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.06 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -196% / 28% / -409% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.22% / 0.92% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | -0.22 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.14 | -0.41 |
| residual Sharpe after momentum and reversal | 0.09 | -0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.25 |
| rank IC x 100 | 0.00 | -0.23 |
| IC t-stat | 0.03 | -1.82 |
| P&L t-stat, gross, unsmoothed | -0.22 | -0.68 |
| Sharpe, gross, best-net half-life | -0.08 | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.11 | **0.09** | 0.05 | -0.02 | 0.01 |
| unsmoothed (h0) | -0.14 | -0.17 | 0.06 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.14 | 0.24 | 0.27 | -0.03 | 0.03 | 0.06 | 0.03 | 0.10 | -0.13 | -0.34 | -0.54 | -0.21 | -0.42 | 0.31 | 0.43 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.14 | -3.26% | 2.55% | 20.2% |
| 2 | -0.73 | -0.10 | -2.19% | 1.62% | 12.9% |
| 5 | -0.40 | 0.11 | -1.07% | 1.10% | 8.7% |
| 10 | -0.37 | 0.02 | -0.95% | 0.76% | 6.1% |
| 20 | -0.38 | -0.07 | -1.01% | 0.57% | 4.5% |
| 40 | -0.39 | -0.13 | -1.06% | 0.46% | 3.6% |
| 60 | -0.33 | -0.08 | -0.90% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.05 | -0.08 | -0.02 | -0.01 | -0.03 | 0.02 | -0.01 | -0.01 | 0.01 | -0.02 | -0.02 | 0.05 | 0.09 | 0.06 | -0.02 | -0.03 | 0.05 | 0.09 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.11 | 0.78 | 0.28 | 1.08 | 0.22 | -0.20 | -0.44 |
| 2023 | -0.10 | -0.62 | -1.13 | -1.42 | -2.30 | 0.04 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.11

- Top 1% of name-days: -196% of the gross P&L (28% of the absolute contributions); top 10 names: -409%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.17% against 0.29%).
- Against the market: long side -1.55% a year (Sharpe -0.36), short side 1.76% (Sharpe 0.62; positive = its names lagged the market); long share -736%. Raw: long -0.62%, short 0.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.08% | 0.05 | 0.27 |
| mid | 62% | 0.18% | 0.09 | 0.33 |
| high | 10% | 0.03% | 0.02 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PHR@2019-07-18 | PHR | -0.378% | -132.0% | 437 |
| TGTX@2013-05-30 | TGTX | 0.343% | 119.7% | 270 |
| ASAN@2020-09-30 | ASAN | -0.335% | -116.8% | 501 |
| ACMR@2017-11-03 | ACMR | -0.281% | -98.0% | 501 |
| BEAM@2020-02-06 | BEAM | -0.275% | -95.9% | 460 |
| SMAR@2018-04-27 | SMAR | -0.260% | -90.6% | 501 |
| DOMO@2018-06-29 | DOMO | 0.238% | 83.0% | 501 |
| JBL@2004-01-02 | JBL | 0.233% | 81.2% | 501 |
| DCT@2020-08-14 |  | -0.231% | -80.6% | 307 |
| RCUS@2018-03-15 | RCUS | -0.227% | -79.2% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00657 | 81.7% | 0.5372% | 94.3% |  |
| 2022-03-02 | KPTI@2013-11-06 | KPTI | 0.00893 | -39.7% | -0.3549% | -62.3% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00603 | -50.6% | -0.3050% | -53.6% |  |
| 2022-02-22 | KPTI@2013-11-06 | KPTI | 0.01037 | -28.4% | -0.2951% | -51.8% |  |
| 2022-01-31 | DCT@2020-08-14 | DCT | 0.04013 | 6.9% | 0.2788% | 48.9% |  |
| 2022-01-31 | CLSK@2020-01-24 | CLSK | 0.02535 | 10.9% | 0.2761% | 48.5% |  |
| 2023-07-31 | RIMM@2004-01-02 | BB | 0.03148 | 7.4% | 0.2319% | 40.7% |  |
| 2023-07-13 | VSAT@2004-01-02 | VSAT | 0.00803 | -28.5% | -0.2288% | -40.2% |  |
| 2023-03-28 | HRMY@2020-08-19 | HRMY | 0.00873 | -25.8% | -0.2252% | -39.5% |  |
| 2022-01-28 | CLSK@2020-01-24 | CLSK | 0.02610 | 8.6% | 0.2245% | 39.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 284% of the gross P&L (18% of the absolute contributions); top 10 names: 403%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.54% against -0.46%).
- Against the market: long side -2.74% a year (Sharpe -0.58), short side 2.26% (Sharpe 0.67; positive = its names lagged the market); long share 568%. Raw: long -1.82%, short 1.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | 0.36% | 0.19 | 0.27 |
| mid | 206% | -0.95% | -0.35 | 0.33 |
| high | -28% | 0.13% | 0.06 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PHR@2019-07-18 | PHR | -0.661% | 143.3% | 294 |
| CLSK@2020-01-24 | CLSK | -0.502% | 108.8% | 120 |
| DCT@2020-08-14 | DCT | -0.461% | 99.9% | 160 |
| ASAN@2020-09-30 | ASAN | -0.426% | 92.2% | 317 |
| BLI@2004-01-02 | BIG | 0.407% | -88.2% | 225 |
| BILL@2019-12-12 | BILL | 0.364% | -78.9% | 280 |
| U@2020-09-18 | U | 0.356% | -77.1% | 278 |
| SMAR@2018-04-27 | SMAR | -0.335% | 72.6% | 315 |
| BEAM@2020-02-06 | BEAM | -0.302% | 65.5% | 80 |
| ACMR@2017-11-03 | ACMR | -0.301% | 65.3% | 238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00834 | 81.7% | 0.6813% | -74.2% |  |
| 2023-10-18 | APLD@2022-04-13 | APLD | 0.05901 | -11.1% | -0.6539% | 71.3% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.01029 | -50.6% | -0.5208% | 56.7% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | -0.01152 | 40.7% | -0.4687% | 51.1% |  |
| 2023-10-12 | PHR@2019-07-18 | PHR | 0.04783 | -9.1% | -0.4367% | 47.6% |  |
| 2023-05-02 | FCBP@2004-01-02 | PACW | 0.01515 | -27.8% | -0.4209% | 45.9% |  |
| 2022-07-27 | XM@2021-01-28 | XM | 0.04723 | 8.5% | 0.4037% | -44.0% |  |
| 2023-10-20 | APLD@2022-04-13 | APLD | 0.06296 | -6.4% | -0.4021% | 43.8% |  |
| 2023-01-12 | DOMO@2018-06-29 | DOMO | 0.04135 | 9.6% | 0.3967% | -43.2% |  |
| 2023-10-25 | APLD@2022-04-13 | APLD | 0.06856 | -5.7% | -0.3922% | 42.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.17 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **1,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
