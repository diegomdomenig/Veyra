# r2_pm1_resid_mom_beta__vol

Main, risk-equalised sizing (scale=vol).

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0089 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 4.58 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0089 / 4.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.33 | 0.06 |
| residual Sharpe after momentum and reversal | 0.14 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.14 |
| rank IC x 100 | 0.89 | 0.99 |
| IC t-stat | 4.58 | 3.91 |
| P&L t-stat, gross, unsmoothed | 1.09 | 0.20 |
| Sharpe, gross, best-net half-life | 0.41 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.14** | 0.76 | 0.01 | 0.89 |
| unsmoothed (h0) | 0.33 | -0.17 | 0.84 | -0.01 | 0.96 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | 0.18 | 0.03 | -0.04 | -0.02 | 0.89 | -0.02 | 0.47 | 0.12 | -0.38 | -0.40 | -0.29 | -0.32 | 0.33 | 0.87 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.33 | -0.25% | 1.28% | 10.1% |
| 2 | 0.09 | 0.32 | 0.36% | 0.64% | 5.1% |
| 5 | 0.13 | 0.32 | 0.50% | 0.49% | 3.9% |
| 10 | 0.14 | 0.32 | 0.53% | 0.42% | 3.3% |
| 20 | 0.15 | 0.32 | 0.57% | 0.37% | 3.0% |
| 40 | 0.20 | 0.36 | 0.72% | 0.35% | 2.8% |
| 60 | 0.25 | 0.41 | 0.90% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.89 | 0.87 | 0.87 | 0.86 | 0.87 | 0.87 | 0.87 | 0.87 | 0.86 | 0.85 | 0.85 | 0.84 | 0.82 | 0.82 | 0.81 | 0.82 | 0.82 | 0.82 | 0.81 | 0.79 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 0.68 | 0.45 | 0.41 | -0.15 | 0.68 | 0.45 |
| 2013 | 0.63 | 0.94 | 0.67 | 0.66 | 0.01 | 0.94 | 0.67 |
| 2014 | 0.62 | 0.45 | 0.18 | 0.55 | -0.11 | 0.45 | 0.18 |
| 2015 | 2.32 | 1.81 | 1.67 | 1.75 | 1.42 | 1.81 | 1.67 |
| 2016 | -0.06 | -1.64 | -1.81 | -1.47 | -1.96 | -1.64 | -1.81 |
| 2017 | 1.06 | 0.84 | 0.61 | 0.85 | 0.34 | 0.84 | 0.61 |
| 2018 | 1.12 | 0.68 | 0.49 | 0.94 | 0.51 | 0.68 | 0.49 |
| 2019 | 0.11 | -0.68 | -0.83 | -0.81 | -1.19 | -0.68 | -0.83 |
| 2020 | 1.16 | 0.55 | 0.44 | -0.01 | -0.23 | 0.55 | 0.44 |
| 2021 | 1.20 | 0.92 | 0.77 | 0.92 | 0.49 | 0.92 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -78% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.52% against 1.49%).
- Against the market: long side 0.88% a year (Sharpe 0.38), short side 0.61% (Sharpe 0.33; positive = its names lagged the market); long share 59%. Raw: long 8.75%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.17% | 0.17 | 0.30 |
| mid | 54% | 0.80% | 0.54 | 0.33 |
| high | 35% | 0.52% | 0.31 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.034% | 2.3% | 2517 |
| ODFL@2004-01-02 | ODFL | 0.033% | 2.2% | 2517 |
| GNRC@2010-02-11 | GNRC | 0.030% | 2.0% | 2517 |
| SCST@2004-01-02 | SAIA | 0.030% | 2.0% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.030% | 2.0% | 1407 |
| ADS@2004-01-02 | ADS | 0.030% | 2.0% | 2517 |
| POOL@2004-01-02 | POOL | 0.030% | 2.0% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.028% | 1.8% | 2517 |
| RNG@2013-09-27 | RNG | 0.025% | 1.7% | 1616 |
| LSCC@2004-01-02 | LSCC | 0.025% | 1.7% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00047 | 230.9% | -0.1082% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00069 | 145.0% | 0.1004% | 0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00071 | 140.1% | 0.0999% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00137 | 69.2% | 0.0948% | 0.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00094 | 98.0% | 0.0920% | 0.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00088 | 101.1% | 0.0891% | 0.6% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | 0.00104 | -78.8% | -0.0816% | -0.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00108 | -75.5% | 0.0813% | 0.5% |  |
| 2019-02-22 | KHC@2015-07-06 | KHC | -0.00287 | -27.5% | 0.0789% | 0.5% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00100 | -73.5% | -0.0737% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: -115% of the gross P&L (11% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.26% against 1.27%).
- Against the market: long side 0.84% a year (Sharpe 0.35), short side 0.43% (Sharpe 0.22; positive = its names lagged the market); long share 66%. Raw: long 8.70%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.30 |
| mid | 65% | 0.83% | 0.54 | 0.33 |
| high | 33% | 0.42% | 0.24 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.036% | 2.9% | 2517 |
| SCST@2004-01-02 | SAIA | 0.033% | 2.6% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.028% | 2.2% | 1407 |
| GNRC@2010-02-11 | GNRC | 0.027% | 2.1% | 2517 |
| ODFL@2004-01-02 | ODFL | 0.025% | 2.0% | 2517 |
| ADS@2004-01-02 | ADS | 0.025% | 2.0% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.024% | 1.9% | 1579 |
| FIZ@2004-01-02 | FIZZ | 0.024% | 1.9% | 1471 |
| LL@2007-11-09 | LL | 0.024% | 1.9% | 2075 |
| MPWR@2004-11-19 | MPWR | 0.023% | 1.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00106 | 130.0% | -0.1375% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1311% | -1.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00131 | 69.2% | 0.0908% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00061 | 145.0% | 0.0887% | 0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00088 | 98.0% | 0.0864% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00049 | 171.6% | -0.0837% | -0.7% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00181 | -44.4% | 0.0802% | 0.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00105 | -75.5% | 0.0793% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00079 | 95.1% | -0.0752% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00053 | 140.1% | 0.0746% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.94 | 1.15 |

## Trials

Trials in this window, every evaluation counted: **8,430**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
