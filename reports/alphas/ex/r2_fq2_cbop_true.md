# r2_fq2_cbop_true

Cash-based operating profitability: (OP - d receivables - d inventory + d payables + d deferred revenue) / assets a year earlier, changes over 4 quarters; ex-financials.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.35 |
| IC t-stat (Newey-West, 10 lags) | 6.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 6.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.18 |
| residual Sharpe after momentum and reversal | 0.71 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.32 |
| rank IC x 100 | 0.67 | 0.91 |
| IC t-stat | 6.95 | 5.50 |
| P&L t-stat, gross, unsmoothed | 2.10 | 0.50 |
| Sharpe, gross, best-net half-life | 0.73 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.02 |
| best-net half-life | 0 | 0 |
| style R² | 0.31 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.71** | 0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.73 | 0.71 | 0.05 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.14 | -0.31 | 0.09 | 0.04 | -0.19 | 0.08 | 0.03 | 0.05 | 0.17 | 0.02 | -0.08 | 0.41 | -0.04 | -0.02 | 0.31 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.73 | 0.82% | 0.36% | 2.8% |
| 2 | 0.36 | 0.65 | 0.70% | 0.31% | 2.5% |
| 5 | 0.31 | 0.59 | 0.60% | 0.30% | 2.3% |
| 10 | 0.26 | 0.54 | 0.51% | 0.29% | 2.3% |
| 20 | 0.26 | 0.54 | 0.48% | 0.28% | 2.2% |
| 40 | 0.33 | 0.61 | 0.61% | 0.27% | 2.2% |
| 60 | 0.38 | 0.67 | 0.71% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.65 | 0.63 | 0.62 | 0.61 | 0.61 | 0.60 | 0.60 | 0.59 | 0.58 | 0.58 | 0.57 | 0.57 | 0.56 | 0.56 | 0.57 | 0.57 | 0.56 | 0.56 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | -0.30 | -0.65 | -0.30 | -0.65 | -0.30 | -0.65 |
| 2013 | -0.01 | -0.86 | -1.26 | -0.86 | -1.26 | -0.86 | -1.26 |
| 2014 | 0.91 | 0.33 | -0.01 | 0.33 | -0.01 | 0.33 | -0.01 |
| 2015 | 0.74 | 1.91 | 1.54 | 1.91 | 1.54 | 1.91 | 1.54 |
| 2016 | 0.45 | 1.10 | 0.72 | 1.10 | 0.72 | 1.10 | 0.72 |
| 2017 | 0.86 | 0.12 | -0.25 | 0.12 | -0.25 | 0.12 | -0.25 |
| 2018 | 1.11 | 2.27 | 1.93 | 2.27 | 1.93 | 2.27 | 1.93 |
| 2019 | 0.10 | -0.80 | -1.16 | -0.80 | -1.16 | -0.80 | -1.16 |
| 2020 | 0.29 | -0.15 | -0.41 | -0.15 | -0.41 | -0.15 | -0.41 |
| 2021 | 1.83 | 2.69 | 2.46 | 2.69 | 2.46 | 2.69 | 2.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -70% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.73% against 1.42%).
- Against the market: long side 0.97% a year (Sharpe 0.55), short side 0.43% (Sharpe 0.21; positive = its names lagged the market); long share 69%. Raw: long 8.84%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.62% | 0.58 | 0.32 |
| mid | 34% | 0.49% | 0.46 | 0.34 |
| high | 22% | 0.31% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.071% | -5.0% | 2285 |
| ALNY@2004-05-28 | ALNY | -0.068% | -4.7% | 2517 |
| MED@2004-01-02 | MED | 0.063% | 4.5% | 2465 |
| STMP@2004-01-02 |  | 0.061% | 4.3% | 2424 |
| SGMS@2004-01-02 | SGMS | 0.052% | 3.7% | 2358 |
| NTLA@2016-05-06 | NTLA | 0.051% | 3.6% | 1048 |
| TASR@2004-01-02 | AXON | 0.051% | 3.6% | 2266 |
| UBNT@2011-10-14 | UI | 0.050% | 3.5% | 2300 |
| MANH@2004-01-02 | MANH | 0.049% | 3.4% | 2480 |
| CVNA@2017-04-28 | CVNA | -0.048% | -3.4% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00226 | 146.0% | 0.3301% | 2.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00106 | 295.4% | -0.3138% | -2.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00225 | 130.4% | 0.2935% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00174 | 168.1% | -0.2927% | -2.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00124 | 199.7% | 0.2470% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00123 | 171.6% | -0.2119% | -1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00208 | 99.8% | 0.2075% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00115 | 170.8% | -0.1970% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1803% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00158 | 114.4% | -0.1802% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.56 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **53,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
