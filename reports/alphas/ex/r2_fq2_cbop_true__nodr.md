# r2_fq2_cbop_true__nodr

As the main score without the deferred-revenue term (variant b).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.57 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -88% / 12% / 45% |
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 5.93 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 5.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.08 |
| residual Sharpe after momentum and reversal | 0.57 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.22 |
| rank IC x 100 | 0.59 | 0.85 |
| IC t-stat | 5.93 | 5.01 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.23 |
| Sharpe, gross, best-net half-life | 0.51 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.57** | 0.00 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.51 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.35 | 0.09 | 0.05 | -0.19 | -0.03 | 0.09 | -0.04 | 0.15 | 0.08 | -0.04 | 0.45 | -0.00 | -0.13 | 0.31 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.50 | 0.39% | 0.36% | 2.8% |
| 2 | 0.15 | 0.44 | 0.31% | 0.31% | 2.4% |
| 5 | 0.12 | 0.39 | 0.23% | 0.29% | 2.3% |
| 10 | 0.08 | 0.36 | 0.17% | 0.28% | 2.3% |
| 20 | 0.08 | 0.35 | 0.16% | 0.28% | 2.2% |
| 40 | 0.16 | 0.44 | 0.31% | 0.27% | 2.2% |
| 60 | 0.23 | 0.51 | 0.43% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.57 | 0.56 | 0.55 | 0.54 | 0.54 | 0.53 | 0.53 | 0.52 | 0.51 | 0.51 | 0.50 | 0.49 | 0.49 | 0.48 | 0.49 | 0.49 | 0.49 | 0.49 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | -0.67 | -1.00 | -0.45 | -0.82 | -0.67 | -1.00 |
| 2013 | -0.00 | -0.36 | -0.70 | -0.83 | -1.22 | -0.36 | -0.70 |
| 2014 | 0.85 | -0.02 | -0.33 | 0.47 | 0.12 | -0.02 | -0.33 |
| 2015 | 0.62 | 1.57 | 1.24 | 1.49 | 1.13 | 1.57 | 1.24 |
| 2016 | 0.51 | 0.87 | 0.55 | 1.26 | 0.90 | 0.87 | 0.55 |
| 2017 | 0.73 | -0.72 | -1.04 | -0.38 | -0.75 | -0.72 | -1.04 |
| 2018 | 0.95 | 1.88 | 1.57 | 1.90 | 1.56 | 1.88 | 1.57 |
| 2019 | 0.08 | -0.98 | -1.30 | -0.82 | -1.18 | -0.98 | -1.30 |
| 2020 | 0.07 | -0.18 | -0.42 | -0.67 | -0.92 | -0.18 | -0.42 |
| 2021 | 1.69 | 2.43 | 2.25 | 2.26 | 2.05 | 2.43 | 2.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -88% of the gross P&L (12% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.17% against 0.96%).
- Against the market: long side 0.67% a year (Sharpe 0.39), short side 0.27% (Sharpe 0.13; positive = its names lagged the market); long share 71%. Raw: long 8.54%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.36% | 0.36 | 0.32 |
| mid | 18% | 0.17% | 0.16 | 0.34 |
| high | 44% | 0.42% | 0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.064% | -6.7% | 2478 |
| MED@2004-01-02 | MED | 0.063% | 6.6% | 2465 |
| SGMS@2004-01-02 | SGMS | 0.063% | 6.6% | 2478 |
| STMP@2004-01-02 |  | 0.062% | 6.5% | 2424 |
| AXSM@2015-11-19 | AXSM | 0.057% | 5.9% | 695 |
| MANH@2004-01-02 | MANH | 0.052% | 5.5% | 2480 |
| UBNT@2011-10-14 | UI | 0.050% | 5.3% | 2307 |
| ENPH@2012-03-30 | ENPH | 0.048% | 5.1% | 705 |
| ETSY@2015-04-16 | ETSY | 0.048% | 5.0% | 1449 |
| ABMD@2004-01-02 | ABMD | 0.047% | 5.0% | 2410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00223 | 146.0% | 0.3260% | 3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00104 | 295.4% | -0.3074% | -3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00180 | 168.1% | -0.3020% | -3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00210 | 130.4% | 0.2739% | 2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00135 | 171.6% | -0.2310% | -2.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00132 | 170.8% | -0.2260% | -2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00106 | 199.7% | 0.2114% | 2.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00205 | 99.8% | 0.2041% | 2.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00188 | 97.6% | -0.1840% | -1.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00237 | 70.5% | 0.1675% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -105% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.25% against 1.00%).
- Against the market: long side 0.72% a year (Sharpe 0.43), short side 0.24% (Sharpe 0.11; positive = its names lagged the market); long share 75%. Raw: long 8.60%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.51% | 0.48 | 0.32 |
| mid | 28% | 0.28% | 0.26 | 0.34 |
| high | 21% | 0.21% | 0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -6.8% | 2285 |
| MED@2004-01-02 | MED | 0.062% | 6.2% | 2465 |
| STMP@2004-01-02 |  | 0.061% | 6.1% | 2424 |
| SGMS@2004-01-02 | SGMS | 0.061% | 6.1% | 2358 |
| TSLA@2010-06-29 | TSLA | -0.058% | -5.8% | 2478 |
| MANH@2004-01-02 | MANH | 0.051% | 5.1% | 2480 |
| ALNY@2004-05-28 | ALNY | -0.049% | -4.9% | 2517 |
| UBNT@2011-10-14 | UI | 0.048% | 4.8% | 2307 |
| CVNA@2017-04-28 | CVNA | -0.048% | -4.8% | 903 |
| MRNA@2018-12-07 | MRNA | -0.047% | -4.7% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00223 | 146.0% | 0.3258% | 3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00225 | 130.4% | 0.2936% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00174 | 168.1% | -0.2917% | -2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00097 | 295.4% | -0.2863% | -2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00117 | 199.7% | 0.2335% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00127 | 171.6% | -0.2178% | -2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 230.9% | 0.2147% | 2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00121 | 170.8% | -0.2060% | -2.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00201 | 99.8% | 0.2011% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1806% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.46 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **54,406**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
