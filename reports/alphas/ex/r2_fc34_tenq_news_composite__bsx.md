# r2_fc34_tenq_news_composite__bsx

B residualised on eps_sue, revenue_sue and the cash-flow surprise SUR(cfo_q / assets[1]) (what the other components add to FC31); DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 14% / 9% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.94% / -0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.18 |
| residual Sharpe after momentum and reversal | 0.54 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.42 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.53 | 0.23 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.62 |
| Sharpe, gross, best-net half-life | 0.44 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.54** | -0.03 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.19 | 0.30 | -0.05 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.03 | -0.03 | 0.00 | 0.07 | -0.11 | 0.08 | -0.28 | 0.03 | 0.04 | 0.02 | 0.07 | 0.10 | -0.01 | 0.10 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.19 | -2.97% | 3.23% | 25.6% |
| 2 | -0.87 | 0.10 | -2.06% | 2.06% | 16.3% |
| 5 | -0.71 | 0.09 | -1.36% | 1.29% | 10.3% |
| 10 | -0.36 | 0.35 | -0.55% | 0.84% | 6.6% |
| 20 | -0.17 | 0.35 | -0.26% | 0.54% | 4.3% |
| 40 | -0.02 | 0.41 | -0.04% | 0.41% | 3.2% |
| 60 | 0.04 | 0.44 | 0.06% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | -0.02 | 0.01 | -0.00 | -0.01 | -0.02 | -0.06 | -0.02 | -0.02 | -0.06 | -0.01 | -0.01 | -0.02 | -0.01 | 0.00 | -0.01 | -0.00 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.16 | -0.11 | -1.50 | -2.68 | 0.16 | -0.11 |
| 2013 | 0.23 | 1.05 | 0.55 | 1.55 | -0.44 | 1.05 | 0.55 |
| 2014 | 0.09 | 1.66 | 1.12 | -0.10 | -1.89 | 1.66 | 1.12 |
| 2015 | 0.11 | -0.18 | -0.66 | 0.40 | -1.02 | -0.18 | -0.66 |
| 2016 | 0.00 | 0.97 | 0.49 | 0.25 | -1.15 | 0.97 | 0.49 |
| 2017 | 0.11 | -0.19 | -0.65 | 1.25 | -0.18 | -0.19 | -0.65 |
| 2018 | -0.11 | 0.09 | -0.33 | -1.32 | -2.74 | 0.09 | -0.33 |
| 2019 | 0.08 | 0.02 | -0.44 | 0.96 | -0.49 | 0.02 | -0.44 |
| 2020 | -0.18 | -0.47 | -0.85 | 0.34 | -0.55 | -0.47 | -0.85 |
| 2021 | -0.10 | 1.78 | 1.44 | -0.16 | -1.56 | 1.78 | 1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 96% of the gross P&L (14% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.43% against 0.67%).
- Against the market: long side 0.94% a year (Sharpe 0.62), short side -0.29% (Sharpe -0.18; positive = its names lagged the market); long share 144%. Raw: long 8.82%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.11% | 0.12 | 0.29 |
| mid | 18% | 0.12% | 0.13 | 0.31 |
| high | 65% | 0.44% | 0.45 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.102% | 15.1% | 2023 |
| BIIB@2004-01-02 | BIIB | 0.062% | 9.2% | 2517 |
| PTC@2004-01-02 | PAR | -0.059% | -8.7% | 442 |
| VIA.B@2004-01-02 | VIAC | -0.055% | -8.1% | 2517 |
| JOYG@2004-01-02 |  | 0.054% | 8.0% | 1297 |
| CTXS@2004-01-02 | CTXS | 0.052% | 7.8% | 2517 |
| GKOS@2015-06-25 | GKOS | -0.051% | -7.6% | 1042 |
| SOLR@2008-07-24 |  | 0.051% | 7.6% | 311 |
| QCOM@2004-01-02 | QCOM | -0.050% | -7.4% | 2517 |
| W@2014-10-02 | W | -0.049% | -7.2% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-31 | WRNC@2004-01-02 | WRC | 0.00835 | 38.7% | 0.3234% | 4.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00236 | 134.8% | 0.3186% | 4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 230.9% | 0.3007% | 4.5% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.00977 | 29.2% | 0.2852% | 4.2% |  |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01588 | 17.3% | 0.2739% | 4.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00207 | 130.4% | 0.2705% | 4.0% |  |
| 2012-02-17 | GILD@2004-01-02 | GILD | 0.01712 | -14.2% | -0.2439% | -3.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00285 | 84.2% | -0.2397% | -3.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00200 | 114.4% | 0.2282% | 3.4% |  |
| 2012-10-04 | INFA@2004-01-02 | INFA | -0.00998 | -22.6% | 0.2253% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 74% of the gross P&L (19% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.37% against 0.48%).
- Against the market: long side -0.23% a year (Sharpe -0.10), short side 0.72% (Sharpe 0.29; positive = its names lagged the market); long share -49%. Raw: long 6.41%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 0.61% | 0.35 | 0.25 |
| mid | 6% | 0.03% | 0.02 | 0.27 |
| high | -34% | -0.16% | -0.10 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.214% | 45.0% | 475 |
| GCO@2004-01-02 | GCO | 0.210% | 44.1% | 664 |
| RH@2012-11-02 | RH | -0.191% | -40.0% | 550 |
| HIBB@2004-01-02 | HIBB | 0.163% | 34.1% | 680 |
| METH@2004-01-09 | MEI | -0.155% | -32.5% | 335 |
| KMRT@2004-01-02 | SHLD | -0.152% | -31.9% | 380 |
| RSC@2004-01-02 | REX | -0.151% | -31.6% | 501 |
| SGH@2017-05-24 | SGH | -0.134% | -28.1% | 130 |
| AMBA@2012-10-10 | AMBA | 0.128% | 26.8% | 552 |
| ROST@2004-01-02 | ROST | 0.128% | 26.8% | 705 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00733 | 151.2% | 1.1089% | 23.3% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.03503 | 24.8% | -0.8691% | -18.2% |  |
| 2012-07-31 | MGLN@2004-01-06 | MGLN | 0.04765 | -13.2% | -0.6267% | -13.2% |  |
| 2019-01-14 | MW@2004-01-02 | TLRD | 0.03200 | -17.8% | -0.5690% | -11.9% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02814 | -18.3% | -0.5163% | -10.8% |  |
| 2020-04-09 | BLI@2004-01-02 | BIG | 0.02003 | 24.5% | 0.4902% | 10.3% |  |
| 2016-04-13 | CONN@2004-01-02 | CONN | -0.02876 | 16.7% | -0.4802% | -10.1% |  |
| 2020-04-06 | URBN@2004-01-02 | URBN | -0.02251 | 20.0% | -0.4512% | -9.5% |  |
| 2016-01-21 | MU@2004-01-02 | MU | -0.05617 | 8.0% | -0.4471% | -9.4% |  |
| 2015-10-08 | ZUMZ@2005-05-06 | ZUMZ | 0.04274 | 10.2% | 0.4360% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.04 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **82,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
