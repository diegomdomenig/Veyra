# r2_fq2_cbop_true__op_noacq

Control: OP / assets a year earlier among the same firms as __noacq.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.65 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -180% / 14% / 31% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.15 |
| IC t-stat (Newey-West, 10 lags) | 6.52 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 6.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.30% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.05 |
| residual Sharpe after momentum and reversal | 0.45 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.22 |
| rank IC x 100 | 0.52 | 0.68 |
| IC t-stat | 6.52 | 5.49 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.15 |
| Sharpe, gross, best-net half-life | 0.43 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.31 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.45** | 0.05 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.38 | 0.07 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | -0.32 | 0.13 | 0.03 | -0.15 | 0.06 | 0.08 | 0.09 | 0.16 | -0.01 | -0.09 | 0.40 | -0.05 | 0.00 | 0.31 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.42 | 0.30% | 0.40% | 3.2% |
| 2 | 0.13 | 0.39 | 0.28% | 0.34% | 2.7% |
| 5 | 0.11 | 0.37 | 0.24% | 0.32% | 2.6% |
| 10 | 0.10 | 0.35 | 0.21% | 0.31% | 2.5% |
| 20 | 0.10 | 0.35 | 0.21% | 0.30% | 2.4% |
| 40 | 0.14 | 0.39 | 0.29% | 0.29% | 2.3% |
| 60 | 0.18 | 0.43 | 0.38% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.52 | 0.52 | 0.51 | 0.51 | 0.51 | 0.51 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.51 | 0.50 | 0.51 | 0.51 | 0.50 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -1.02 | -1.28 | -1.06 | -1.38 | -1.02 | -1.28 |
| 2013 | -0.04 | -0.55 | -0.84 | -0.85 | -1.20 | -0.55 | -0.84 |
| 2014 | 0.66 | 0.27 | 0.01 | 0.48 | 0.16 | 0.27 | 0.01 |
| 2015 | 0.59 | 1.87 | 1.57 | 1.74 | 1.40 | 1.87 | 1.57 |
| 2016 | 0.28 | -0.09 | -0.39 | 0.22 | -0.12 | -0.09 | -0.39 |
| 2017 | 0.65 | -0.35 | -0.63 | -0.21 | -0.55 | -0.35 | -0.63 |
| 2018 | 0.77 | 1.47 | 1.20 | 1.43 | 1.11 | 1.47 | 1.20 |
| 2019 | 0.37 | -1.04 | -1.34 | -0.95 | -1.29 | -1.04 | -1.34 |
| 2020 | 0.41 | 0.18 | -0.06 | -0.14 | -0.40 | 0.18 | -0.06 |
| 2021 | 1.52 | 2.32 | 2.15 | 2.33 | 2.13 | 2.32 | 2.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -180% of the gross P&L (14% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.32% against 0.91%).
- Against the market: long side 0.60% a year (Sharpe 0.30), short side 0.30% (Sharpe 0.12; positive = its names lagged the market); long share 67%. Raw: long 8.47%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.41% | 0.35 | 0.33 |
| mid | 18% | 0.16% | 0.14 | 0.34 |
| high | 37% | 0.34% | 0.33 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.080% | 8.8% | 2049 |
| TSLA@2010-06-29 | TSLA | -0.075% | -8.2% | 2456 |
| AXSM@2015-11-19 | AXSM | 0.074% | 8.1% | 695 |
| MED@2004-01-02 | MED | 0.073% | 8.0% | 2465 |
| STMP@2004-01-02 |  | 0.067% | 7.3% | 2424 |
| FLGT@2016-09-29 | FLGT | 0.066% | 7.2% | 442 |
| GME@2004-01-02 | GME | -0.066% | -7.2% | 2285 |
| UBNT@2011-10-14 | UI | 0.063% | 6.9% | 2300 |
| W@2014-10-02 | W | -0.063% | -6.9% | 1543 |
| REGN@2004-01-02 | REGN | 0.062% | 6.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00155 | 295.4% | -0.4588% | -5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00249 | 168.1% | -0.4187% | -4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00258 | 130.4% | 0.3365% | 3.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00154 | 199.7% | 0.3071% | 3.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00169 | 170.8% | -0.2885% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00165 | 171.6% | -0.2827% | -3.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00305 | 70.5% | 0.2153% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00138 | 151.2% | -0.2092% | -2.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00247 | -81.2% | 0.2008% | 2.2% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00215 | -92.8% | 0.1991% | 2.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -187% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.35% against 0.95%).
- Against the market: long side 0.62% a year (Sharpe 0.31), short side 0.31% (Sharpe 0.12; positive = its names lagged the market); long share 66%. Raw: long 8.48%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.52% | 0.42 | 0.34 |
| mid | 27% | 0.26% | 0.21 | 0.34 |
| high | 18% | 0.17% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.083% | -8.8% | 1249 |
| MED@2004-01-02 | MED | 0.078% | 8.2% | 2465 |
| SGMS@2004-01-02 | SGMS | 0.072% | 7.6% | 1222 |
| FLGT@2016-09-29 | FLGT | 0.071% | 7.4% | 442 |
| ALNY@2004-05-28 | ALNY | -0.066% | -7.0% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.063% | -6.7% | 2406 |
| ACAD@2004-05-27 | ACAD | -0.063% | -6.7% | 2245 |
| MANH@2004-01-02 | MANH | 0.062% | 6.5% | 2424 |
| UBNT@2011-10-14 | UI | 0.061% | 6.5% | 2300 |
| ENPH@2012-03-30 | ENPH | 0.059% | 6.2% | 629 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00137 | 295.4% | -0.4049% | -4.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00233 | 168.1% | -0.3924% | -4.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00289 | 130.4% | 0.3767% | 4.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00305 | 97.6% | -0.2982% | -3.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00143 | 199.7% | 0.2866% | 3.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00161 | 170.8% | -0.2742% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00156 | 171.6% | -0.2677% | -2.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00170 | 151.2% | -0.2567% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2241% | -2.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00301 | 70.5% | 0.2127% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.37 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **54,490**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
