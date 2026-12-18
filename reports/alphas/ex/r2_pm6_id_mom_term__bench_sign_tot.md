# r2_pm6_id_mom_term__bench_sign_tot

Benchmark: up/down-day balance of the industry-relative total return, 12-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.26 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.48 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -150% / 13% / 6% |
| rank IC (1 session ahead), mean | 0.0099 |
| IC information ratio, annualised | 1.99 |
| IC t-stat (Newey-West, 10 lags) | 6.62 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0099 / 6.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.81% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.20 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.43 | 0.19 |
| residual Sharpe after momentum and reversal | 0.26 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.25 |
| rank IC x 100 | 0.99 | 1.12 |
| IC t-stat | 6.62 | 5.67 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.64 |
| Sharpe, gross, best-net half-life | 0.43 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.83 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.44 | **0.26** | 0.72 | -0.01 | 0.86 |
| unsmoothed (h0) | 0.43 | 0.20 | 0.73 | 0.01 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.16 | 0.08 | 0.04 | -0.04 | -0.06 | 0.86 | 0.00 | 0.43 | 0.17 | -0.35 | -0.37 | -0.23 | -0.26 | 0.32 | 0.83 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.43 | 0.09% | 1.19% | 9.4% |
| 2 | 0.20 | 0.43 | 0.72% | 0.57% | 4.5% |
| 5 | 0.25 | 0.44 | 0.88% | 0.42% | 3.3% |
| 10 | 0.25 | 0.43 | 0.89% | 0.35% | 2.8% |
| 20 | 0.24 | 0.40 | 0.82% | 0.31% | 2.5% |
| 40 | 0.22 | 0.38 | 0.75% | 0.29% | 2.3% |
| 60 | 0.23 | 0.39 | 0.76% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.99 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 | 0.99 | 0.98 | 0.97 | 0.97 | 0.97 | 0.96 | 0.96 | 0.95 | 0.95 | 0.94 | 0.94 | 0.94 | 0.93 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 0.62 | 0.33 | 0.40 | -0.22 | 0.73 | 0.48 |
| 2013 | 0.75 | 0.53 | 0.21 | 0.51 | -0.21 | 0.53 | 0.24 |
| 2014 | 0.77 | 0.12 | -0.23 | 0.38 | -0.40 | -0.04 | -0.36 |
| 2015 | 1.94 | 1.72 | 1.55 | 1.73 | 1.39 | 1.67 | 1.52 |
| 2016 | 0.19 | -0.89 | -1.10 | -0.79 | -1.24 | -0.95 | -1.14 |
| 2017 | 1.26 | 0.93 | 0.68 | 1.05 | 0.52 | 0.94 | 0.72 |
| 2018 | 1.16 | 0.97 | 0.74 | 1.00 | 0.52 | 0.97 | 0.76 |
| 2019 | 0.43 | -0.69 | -0.87 | -0.64 | -1.04 | -0.70 | -0.87 |
| 2020 | 1.35 | 0.49 | 0.37 | 0.37 | 0.14 | 0.51 | 0.39 |
| 2021 | 1.34 | 0.69 | 0.52 | 0.56 | 0.22 | 0.70 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.44

- Top 1% of name-days: -150% of the gross P&L (13% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.68% against 1.55%).
- Against the market: long side 0.72% a year (Sharpe 0.39), short side 0.81% (Sharpe 0.45; positive = its names lagged the market); long share 47%. Raw: long 8.59%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.17% | 0.14 | 0.32 |
| mid | 58% | 0.91% | 0.57 | 0.34 |
| high | 31% | 0.48% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.053% | -3.4% | 2285 |
| AMC@2013-12-18 | AMC | -0.042% | -2.7% | 1491 |
| TSLA@2010-06-29 | TSLA | 0.037% | 2.4% | 2517 |
| PCYC@2004-01-02 |  | 0.034% | 2.2% | 857 |
| NVAX@2004-01-02 | NVAX | -0.033% | -2.1% | 985 |
| PAYC@2014-04-15 | PAYC | 0.032% | 2.1% | 1701 |
| RGEN@2004-01-02 | RGEN | 0.032% | 2.0% | 1911 |
| ARIA@2004-01-02 |  | 0.032% | 2.0% | 1257 |
| SCST@2004-01-02 | SAIA | 0.031% | 2.0% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.030% | 1.9% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00109 | 295.4% | -0.3217% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00059 | 281.1% | -0.1661% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00156 | 95.2% | -0.1485% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00093 | 146.0% | -0.1357% | -0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00166 | 81.1% | -0.1347% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00101 | 130.0% | -0.1318% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00151 | 85.8% | -0.1300% | -0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00120 | 103.9% | -0.1248% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00061 | 199.7% | 0.1219% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00090 | 134.8% | -0.1207% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -158% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.66% against 1.52%).
- Against the market: long side 0.76% a year (Sharpe 0.41), short side 0.75% (Sharpe 0.41; positive = its names lagged the market); long share 50%. Raw: long 8.63%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.10% | 0.09 | 0.32 |
| mid | 62% | 0.95% | 0.60 | 0.34 |
| high | 31% | 0.47% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.048% | -3.2% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.040% | 2.6% | 2517 |
| AMC@2013-12-18 | AMC | -0.040% | -2.6% | 1491 |
| PCYC@2004-01-02 |  | 0.034% | 2.2% | 857 |
| NVAX@2004-01-02 | NVAX | -0.034% | -2.2% | 985 |
| PAYC@2014-04-15 | PAYC | 0.033% | 2.1% | 1701 |
| SCST@2004-01-02 | SAIA | 0.032% | 2.1% | 2517 |
| ARIA@2004-01-02 |  | 0.031% | 2.1% | 1257 |
| RGEN@2004-01-02 | RGEN | 0.031% | 2.1% | 1911 |
| SIG@2004-11-16 | SIG | 0.030% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00108 | 295.4% | -0.3186% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00054 | 281.1% | -0.1506% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00112 | 130.0% | -0.1457% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00148 | 95.2% | -0.1410% | -0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00091 | 146.0% | -0.1325% | -0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00163 | 81.1% | -0.1322% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00154 | 85.8% | -0.1319% | -0.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00175 | 69.6% | 0.1221% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00059 | 199.7% | 0.1188% | 0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00120 | 97.6% | -0.1170% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 1.07 | 1.26 |

## Trials

Trials in this window, every evaluation counted: **5,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
