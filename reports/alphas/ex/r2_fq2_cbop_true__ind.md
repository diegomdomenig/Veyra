# r2_fq2_cbop_true__ind

The main score minus its 2-digit-SIC median that session (variant e).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 2.24 |
| IC t-stat (Newey-West, 10 lags) | 6.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0062 / 6.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.14 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.14 |
| residual Sharpe after momentum and reversal | 0.64 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.29 |
| rank IC x 100 | 0.62 | 0.87 |
| IC t-stat | 6.54 | 5.28 |
| P&L t-stat, gross, unsmoothed | 1.92 | 0.41 |
| Sharpe, gross, best-net half-life | 0.66 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | -0.01 |
| best-net half-life | 0 | 60 |
| style R² | 0.30 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.64** | 0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.66 | 0.64 | 0.05 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.29 | 0.09 | 0.03 | -0.17 | 0.10 | 0.03 | 0.05 | 0.15 | 0.02 | -0.08 | 0.41 | -0.03 | -0.02 | 0.30 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.66 | 0.65% | 0.36% | 2.9% |
| 2 | 0.29 | 0.58 | 0.54% | 0.31% | 2.4% |
| 5 | 0.24 | 0.52 | 0.44% | 0.29% | 2.3% |
| 10 | 0.19 | 0.48 | 0.36% | 0.28% | 2.2% |
| 20 | 0.19 | 0.47 | 0.35% | 0.27% | 2.2% |
| 40 | 0.27 | 0.55 | 0.49% | 0.27% | 2.1% |
| 60 | 0.34 | 0.62 | 0.61% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.60 | 0.58 | 0.58 | 0.56 | 0.56 | 0.56 | 0.56 | 0.55 | 0.54 | 0.54 | 0.53 | 0.53 | 0.52 | 0.52 | 0.53 | 0.53 | 0.52 | 0.52 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | -0.56 | -0.93 | -0.56 | -0.93 | -0.56 | -0.93 |
| 2013 | -0.08 | -1.14 | -1.59 | -1.14 | -1.59 | -1.14 | -1.59 |
| 2014 | 0.86 | 0.05 | -0.31 | 0.05 | -0.31 | 0.05 | -0.31 |
| 2015 | 0.65 | 1.91 | 1.53 | 1.91 | 1.53 | 1.91 | 1.53 |
| 2016 | 0.39 | 0.85 | 0.47 | 0.85 | 0.47 | 0.85 | 0.47 |
| 2017 | 0.85 | 0.31 | -0.08 | 0.31 | -0.08 | 0.31 | -0.08 |
| 2018 | 1.10 | 2.28 | 1.93 | 2.28 | 1.93 | 2.28 | 1.93 |
| 2019 | 0.06 | -0.83 | -1.19 | -0.83 | -1.19 | -0.83 | -1.19 |
| 2020 | 0.29 | -0.06 | -0.32 | -0.06 | -0.32 | -0.06 | -0.32 |
| 2021 | 1.72 | 2.65 | 2.41 | 2.65 | 2.41 | 2.65 | 2.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -64% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.56% against 1.26%).
- Against the market: long side 0.98% a year (Sharpe 0.58), short side 0.26% (Sharpe 0.13; positive = its names lagged the market); long share 79%. Raw: long 8.86%, short -7.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.60% | 0.57 | 0.32 |
| mid | 36% | 0.46% | 0.44 | 0.34 |
| high | 16% | 0.21% | 0.21 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -5.2% | 2285 |
| MED@2004-01-02 | MED | 0.063% | 5.0% | 2465 |
| UBNT@2011-10-14 | UI | 0.061% | 4.8% | 2300 |
| ALNY@2004-05-28 | ALNY | -0.059% | -4.7% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.052% | 4.1% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.051% | 4.0% | 705 |
| MANH@2004-01-02 | MANH | 0.050% | 4.0% | 2480 |
| AMD@2004-01-02 | AMD | 0.049% | 3.9% | 1472 |
| SGMS@2004-01-02 | SGMS | 0.049% | 3.9% | 2358 |
| ABMD@2004-01-02 | ABMD | 0.047% | 3.7% | 2410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2907% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00194 | 146.0% | 0.2838% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00130 | 199.7% | 0.2592% | 2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00197 | 130.4% | 0.2564% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00135 | 171.6% | -0.2319% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00123 | 168.1% | -0.2063% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1990% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00104 | 170.8% | -0.1784% | -1.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00168 | 99.8% | 0.1674% | 1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00175 | 91.1% | 0.1594% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.55 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **54,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
