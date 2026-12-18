# r2_pm6_id_mom_term

T-stat of the industry-relative open-to-close return over t-252..t-22, z (catalogue main).

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.50 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0070 / 4.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.31% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.99% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.44 | 0.03 |
| residual Sharpe after momentum and reversal | 0.50 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.20 |
| rank IC x 100 | 0.70 | 0.82 |
| IC t-stat | 4.50 | 3.68 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.09 |
| Sharpe, gross, best-net half-life | 0.55 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.82 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.50** | 0.67 | -0.00 | 0.81 |
| unsmoothed (h0) | 0.44 | 0.30 | 0.74 | -0.02 | 0.89 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.07 | 0.03 | -0.04 | -0.10 | 0.86 | 0.01 | 0.42 | 0.16 | -0.35 | -0.37 | -0.22 | -0.28 | 0.25 | 0.82 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.44 | 0.11% | 1.21% | 9.6% |
| 2 | 0.21 | 0.44 | 0.75% | 0.58% | 4.6% |
| 5 | 0.27 | 0.46 | 0.94% | 0.43% | 3.5% |
| 10 | 0.30 | 0.47 | 1.04% | 0.36% | 2.9% |
| 20 | 0.32 | 0.48 | 1.10% | 0.32% | 2.5% |
| 40 | 0.35 | 0.51 | 1.19% | 0.30% | 2.4% |
| 60 | 0.39 | 0.55 | 1.31% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.69 | 0.70 | 0.70 | 0.70 | 0.70 | 0.71 | 0.72 | 0.71 | 0.70 | 0.71 | 0.70 | 0.69 | 0.69 | 0.69 | 0.70 | 0.70 | 0.71 | 0.71 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 1.35 | 1.14 | 0.91 | 0.38 | 1.35 | 1.14 |
| 2013 | 0.54 | 1.45 | 1.20 | 1.09 | 0.43 | 1.45 | 1.20 |
| 2014 | 0.50 | 0.67 | 0.39 | 0.96 | 0.26 | 0.67 | 0.39 |
| 2015 | 1.68 | 1.53 | 1.38 | 1.60 | 1.24 | 1.53 | 1.38 |
| 2016 | 0.04 | -0.54 | -0.71 | -0.34 | -0.88 | -0.54 | -0.71 |
| 2017 | 0.62 | 1.11 | 0.90 | 1.10 | 0.58 | 1.11 | 0.90 |
| 2018 | 1.45 | 1.32 | 1.14 | 1.57 | 1.14 | 1.32 | 1.14 |
| 2019 | 0.26 | -0.52 | -0.66 | -0.40 | -0.79 | -0.52 | -0.66 |
| 2020 | 0.57 | 0.21 | 0.09 | -0.51 | -0.75 | 0.21 | 0.09 |
| 2021 | 0.68 | 0.30 | 0.16 | 0.10 | -0.32 | 0.30 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -54% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.87% against 1.85%).
- Against the market: long side 0.85% a year (Sharpe 0.45), short side 0.99% (Sharpe 0.59; positive = its names lagged the market); long share 46%. Raw: long 8.72%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.77% | 0.66 | 0.33 |
| mid | 51% | 0.93% | 0.62 | 0.34 |
| high | 8% | 0.15% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.051% | -2.8% | 525 |
| AMC@2013-12-18 | AMC | -0.042% | -2.3% | 1491 |
| ENPH@2012-03-30 | ENPH | 0.040% | 2.1% | 989 |
| CVNA@2017-04-28 | CVNA | 0.039% | 2.1% | 903 |
| TGH@2007-10-10 | TGH | 0.038% | 2.1% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.035% | -1.9% | 985 |
| EHTH@2006-10-13 | EHTH | 0.033% | 1.8% | 1824 |
| MOXC@2016-11-15 | MOXC | -0.032% | -1.7% | 85 |
| IMMU@2004-01-02 |  | 0.031% | 1.7% | 926 |
| WLT@2004-01-02 | WLT | 0.031% | 1.7% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00117 | 230.9% | -0.2692% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00181 | 145.0% | 0.2618% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2216% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00209 | 95.2% | -0.1993% | -1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00130 | 146.0% | -0.1896% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00123 | 140.1% | 0.1726% | 0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00186 | 85.8% | -0.1593% | -0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00211 | 74.3% | -0.1571% | -0.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00196 | 69.2% | 0.1358% | 0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00076 | 170.8% | -0.1297% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -71% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.56% against 1.57%).
- Against the market: long side 0.81% a year (Sharpe 0.43), short side 0.75% (Sharpe 0.41; positive = its names lagged the market); long share 52%. Raw: long 8.68%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.56% | 0.46 | 0.33 |
| mid | 60% | 0.95% | 0.64 | 0.34 |
| high | 4% | 0.07% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.040% | -2.5% | 525 |
| ENPH@2012-03-30 | ENPH | 0.037% | 2.4% | 989 |
| CVNA@2017-04-28 | CVNA | 0.033% | 2.1% | 903 |
| SCST@2004-01-02 | SAIA | 0.033% | 2.1% | 2517 |
| TGH@2007-10-10 | TGH | 0.031% | 2.0% | 2517 |
| PCYC@2004-01-02 |  | 0.030% | 1.9% | 857 |
| LL@2007-11-09 | LL | 0.029% | 1.9% | 2075 |
| MAXR@2017-10-10 | MAXR | 0.029% | 1.8% | 756 |
| CAND@2004-01-02 | ICON | 0.029% | 1.8% | 1469 |
| SIG@2004-11-16 | SIG | 0.028% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00164 | 171.6% | -0.2809% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00142 | 146.0% | -0.2075% | -1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00130 | 145.0% | 0.1878% | 1.2% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00191 | 74.3% | -0.1418% | -0.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00192 | 69.2% | 0.1329% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00090 | 140.1% | 0.1263% | 0.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00136 | 91.1% | -0.1234% | -0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00125 | 97.6% | -0.1222% | -0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00143 | 83.0% | -0.1184% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00068 | 168.1% | -0.1147% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.74 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **4,496**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
