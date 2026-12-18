# r2_fq2_cbop_true__op_noacq

Control: OP / assets a year earlier among the same firms as __noacq.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -186% / 14% / 31% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.13 |
| IC t-stat (Newey-West, 10 lags) | 6.44 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 6.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.04 |
| residual Sharpe after momentum and reversal | 0.44 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.22 |
| rank IC x 100 | 0.51 | 0.68 |
| IC t-stat | 6.44 | 5.45 |
| P&L t-stat, gross, unsmoothed | 1.14 | 0.12 |
| Sharpe, gross, best-net half-life | 0.43 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.44** | 0.04 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.40 | 0.36 | 0.06 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | -0.32 | 0.12 | 0.03 | -0.15 | 0.05 | 0.07 | 0.09 | 0.16 | -0.01 | -0.09 | 0.40 | -0.05 | 0.00 | 0.31 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.40 | 0.26% | 0.40% | 3.2% |
| 2 | 0.11 | 0.37 | 0.25% | 0.34% | 2.7% |
| 5 | 0.09 | 0.35 | 0.21% | 0.33% | 2.6% |
| 10 | 0.08 | 0.34 | 0.18% | 0.31% | 2.5% |
| 20 | 0.09 | 0.34 | 0.19% | 0.30% | 2.4% |
| 40 | 0.13 | 0.38 | 0.28% | 0.29% | 2.3% |
| 60 | 0.17 | 0.43 | 0.37% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.52 | 0.51 | 0.50 | 0.50 | 0.51 | 0.50 | 0.50 | 0.50 | 0.49 | 0.49 | 0.50 | 0.49 | 0.50 | 0.50 | 0.50 | 0.51 | 0.51 | 0.50 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -1.04 | -1.30 | -1.09 | -1.41 | -1.04 | -1.30 |
| 2013 | -0.04 | -0.55 | -0.85 | -0.85 | -1.20 | -0.55 | -0.85 |
| 2014 | 0.66 | 0.27 | 0.01 | 0.48 | 0.16 | 0.27 | 0.01 |
| 2015 | 0.59 | 1.87 | 1.57 | 1.74 | 1.40 | 1.87 | 1.57 |
| 2016 | 0.28 | -0.09 | -0.39 | 0.22 | -0.12 | -0.09 | -0.39 |
| 2017 | 0.65 | -0.37 | -0.65 | -0.24 | -0.57 | -0.37 | -0.65 |
| 2018 | 0.77 | 1.51 | 1.24 | 1.43 | 1.12 | 1.51 | 1.24 |
| 2019 | 0.35 | -1.06 | -1.36 | -0.99 | -1.33 | -1.06 | -1.36 |
| 2020 | 0.40 | 0.16 | -0.08 | -0.20 | -0.45 | 0.16 | -0.08 |
| 2021 | 1.52 | 2.32 | 2.14 | 2.33 | 2.12 | 2.32 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -186% of the gross P&L (14% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.31% against 0.90%).
- Against the market: long side 0.59% a year (Sharpe 0.30), short side 0.29% (Sharpe 0.12; positive = its names lagged the market); long share 67%. Raw: long 8.46%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.41% | 0.35 | 0.33 |
| mid | 18% | 0.16% | 0.13 | 0.34 |
| high | 36% | 0.33% | 0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.080% | 8.9% | 2049 |
| TSLA@2010-06-29 | TSLA | -0.075% | -8.4% | 2456 |
| AXSM@2015-11-19 | AXSM | 0.074% | 8.2% | 695 |
| MED@2004-01-02 | MED | 0.073% | 8.1% | 2465 |
| STMP@2004-01-02 |  | 0.067% | 7.4% | 2424 |
| FLGT@2016-09-29 | FLGT | 0.066% | 7.3% | 442 |
| GME@2004-01-02 | GME | -0.066% | -7.3% | 2285 |
| W@2014-10-02 | W | -0.063% | -7.0% | 1543 |
| UBNT@2011-10-14 | UI | 0.063% | 7.0% | 2300 |
| REGN@2004-01-02 | REGN | 0.062% | 6.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00155 | 295.4% | -0.4589% | -5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00250 | 168.1% | -0.4207% | -4.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00260 | 130.4% | 0.3386% | 3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00154 | 199.7% | 0.3076% | 3.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00169 | 170.8% | -0.2885% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00165 | 171.6% | -0.2835% | -3.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00306 | 70.5% | 0.2162% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00138 | 151.2% | -0.2089% | -2.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00247 | -81.2% | 0.2007% | 2.2% | yes |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00116 | 172.2% | -0.1995% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -197% of the gross P&L (13% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.32% against 0.91%).
- Against the market: long side 0.59% a year (Sharpe 0.29), short side 0.29% (Sharpe 0.12; positive = its names lagged the market); long share 67%. Raw: long 8.46%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.51% | 0.41 | 0.34 |
| mid | 28% | 0.25% | 0.20 | 0.34 |
| high | 16% | 0.14% | 0.13 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.083% | -9.2% | 1249 |
| MED@2004-01-02 | MED | 0.078% | 8.6% | 2465 |
| SGMS@2004-01-02 | SGMS | 0.072% | 8.0% | 1222 |
| FLGT@2016-09-29 | FLGT | 0.071% | 7.8% | 442 |
| ALNY@2004-05-28 | ALNY | -0.066% | -7.3% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.063% | -7.0% | 2245 |
| TSLA@2010-06-29 | TSLA | -0.063% | -6.9% | 2406 |
| MANH@2004-01-02 | MANH | 0.062% | 6.8% | 2424 |
| UBNT@2011-10-14 | UI | 0.061% | 6.8% | 2300 |
| ENPH@2012-03-30 | ENPH | 0.060% | 6.6% | 629 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00137 | 295.4% | -0.4049% | -4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00235 | 168.1% | -0.3944% | -4.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00291 | 130.4% | 0.3799% | 4.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00306 | 97.6% | -0.2986% | -3.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00143 | 199.7% | 0.2866% | 3.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00161 | 170.8% | -0.2742% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00156 | 171.6% | -0.2682% | -3.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00170 | 151.2% | -0.2566% | -2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2251% | -2.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00302 | 70.5% | 0.2130% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.36 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **6,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
