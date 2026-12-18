# r2_fl31_voluntary_disclosure_abnormal__absdev

FL31 abnormal voluntary disclosure: -|V - base| / sqrt(base + 1) (any departure from the habit is bad: a diagnostic of the inverted U), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63.

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.59 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.68 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.74 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0025 / 4.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.36 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 0.57 | 0.34 |
| residual Sharpe after momentum and reversal | 0.59 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.37 |
| rank IC x 100 | 0.14 | 0.10 |
| IC t-stat | 2.74 | 1.80 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.11 |
| Sharpe, gross, best-net half-life | 0.59 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.11 |
| best-net half-life | 40 | 40 |
| style R² | 0.29 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.63 | **0.59** | 0.10 | -0.02 | 0.13 |
| unsmoothed (h0) | 0.57 | 0.54 | 0.08 | -0.02 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.06 | 0.23 | 0.09 | -0.11 | -0.07 | 0.36 | 0.05 | 0.30 | -0.03 | -0.22 | -0.27 | -0.20 | -0.34 | 0.20 | 0.29 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.57 | -0.39% | 0.83% | 6.6% |
| 2 | -0.09 | 0.60 | -0.12% | 0.60% | 4.7% |
| 5 | -0.02 | 0.59 | -0.02% | 0.50% | 4.0% |
| 10 | 0.06 | 0.61 | 0.07% | 0.44% | 3.5% |
| 20 | 0.15 | 0.63 | 0.20% | 0.37% | 3.0% |
| 40 | 0.17 | 0.59 | 0.24% | 0.32% | 2.6% |
| 60 | 0.17 | 0.56 | 0.24% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.15 | 0.16 | 0.16 | 0.14 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.14 | 0.13 | 0.14 | 0.13 | 0.14 | 0.15 | 0.16 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.50 | -2.06 | -1.24 | -2.35 | -1.66 | -2.16 |
| 2013 | -0.16 | 0.01 | -0.61 | 0.03 | -1.20 | -0.30 | -0.84 |
| 2014 | 0.01 | 0.08 | -0.46 | 0.51 | -0.49 | 0.40 | -0.06 |
| 2015 | 0.07 | -0.02 | -0.57 | 0.13 | -0.94 | -0.03 | -0.50 |
| 2016 | 0.20 | 0.56 | 0.05 | 0.58 | -0.38 | 0.34 | -0.11 |
| 2017 | 0.23 | 1.19 | 0.58 | 0.44 | -0.66 | 1.48 | 0.94 |
| 2018 | 0.45 | 2.64 | 2.13 | 1.99 | 1.06 | 2.66 | 2.21 |
| 2019 | 0.22 | 0.91 | 0.37 | 1.07 | 0.07 | 0.69 | 0.22 |
| 2020 | 0.45 | 2.01 | 1.65 | 1.68 | 1.05 | 2.13 | 1.81 |
| 2021 | 0.08 | -0.30 | -0.69 | -0.19 | -0.89 | -0.45 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.63

- Top 1% of name-days: 14% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.85% against 0.82%).
- Against the market: long side 0.37% a year (Sharpe 0.40), short side 0.43% (Sharpe 0.64; positive = its names lagged the market); long share 46%. Raw: long 8.24%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.57% | 0.79 | 0.33 |
| mid | 52% | 0.42% | 0.57 | 0.34 |
| high | -21% | -0.17% | -0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMD@2004-01-02 | AMD | 0.045% | 5.5% | 1532 |
| AVII@2004-01-02 | SRPT | -0.042% | -5.1% | 2328 |
| FLGT@2016-09-29 | FLGT | 0.041% | 5.0% | 442 |
| PCYC@2004-01-02 |  | -0.041% | -5.0% | 857 |
| ICPT@2012-10-11 | ICPT | 0.039% | 4.8% | 2014 |
| TASR@2004-01-02 | AXON | -0.037% | -4.5% | 2266 |
| TTD@2016-09-21 | TTD | 0.035% | 4.3% | 1070 |
| CCw@2015-06-19 | CC | 0.032% | 3.9% | 1385 |
| TRWH@2019-03-29 | BALY | 0.030% | 3.6% | 442 |
| GME@2004-01-02 | GME | -0.030% | -3.6% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00134 | 281.1% | 0.3761% | 4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00111 | 199.7% | -0.2215% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00114 | 146.0% | 0.1659% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00086 | 168.1% | 0.1437% | 1.8% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | -0.00210 | 64.0% | -0.1341% | -1.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00118 | 110.5% | 0.1309% | 1.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00123 | 103.9% | 0.1282% | 1.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00144 | 81.4% | -0.1170% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1107% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00048 | 230.9% | -0.1102% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.68% against 0.68%).
- Against the market: long side 0.30% a year (Sharpe 0.42), short side 0.36% (Sharpe 0.54; positive = its names lagged the market); long share 45%. Raw: long 8.17%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.47% | 0.68 | 0.33 |
| mid | 56% | 0.39% | 0.55 | 0.34 |
| high | -26% | -0.18% | -0.27 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.041% | 6.0% | 1951 |
| AMD@2004-01-02 | AMD | 0.036% | 5.2% | 1532 |
| TSLA@2010-06-29 | TSLA | 0.036% | 5.2% | 2517 |
| PCYC@2004-01-02 |  | -0.035% | -5.1% | 857 |
| ITCI@2014-01-31 | ITCI | -0.034% | -5.0% | 1595 |
| FLGT@2016-09-29 | FLGT | 0.033% | 4.9% | 442 |
| ESPR@2013-06-26 | ESPR | 0.033% | 4.8% | 1762 |
| CCw@2015-06-19 | CC | 0.032% | 4.7% | 1385 |
| TTD@2016-09-21 | TTD | 0.029% | 4.3% | 1070 |
| BLUE@2013-06-19 | BLUE | 0.029% | 4.2% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00109 | 281.1% | 0.3067% | 4.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2946% | 4.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00090 | 199.7% | -0.1788% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1697% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00110 | 146.0% | 0.1599% | 2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00088 | 172.2% | -0.1509% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 130.4% | -0.1209% | -1.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00102 | 110.5% | 0.1125% | 1.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00108 | 103.9% | 0.1123% | 1.6% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | -0.00172 | 64.0% | -0.1099% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.27 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **32,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
