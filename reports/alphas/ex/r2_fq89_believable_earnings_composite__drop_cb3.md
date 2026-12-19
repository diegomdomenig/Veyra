# r2_fq89_believable_earnings_composite__drop_cb3

Drop-one (variant b): the composite without the 12-quarter cash backing.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.14 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.09 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1580% / 11% / 311% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / -0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.11 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | -0.11 |
| residual Sharpe after momentum and reversal | 0.14 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.02 |
| rank IC x 100 | 0.34 | 0.71 |
| IC t-stat | 3.08 | 3.62 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.30 |
| Sharpe, gross, best-net half-life | 0.02 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.24 |
| best-net half-life | 0 | 60 |
| style R² | 0.54 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **0.14** | -0.12 | -0.01 | 0.07 |
| unsmoothed (h0) | 0.02 | 0.14 | -0.12 | -0.01 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.04 | -0.49 | 0.01 | 0.07 | -0.31 | -0.25 | 0.03 | -0.20 | 0.16 | 0.32 | 0.21 | 0.58 | 0.23 | -0.29 | 0.54 | -0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.02 | -0.61% | 0.40% | 3.2% |
| 2 | -0.30 | -0.03 | -0.63% | 0.32% | 2.5% |
| 5 | -0.32 | -0.06 | -0.67% | 0.29% | 2.3% |
| 10 | -0.35 | -0.09 | -0.72% | 0.28% | 2.2% |
| 20 | -0.36 | -0.11 | -0.73% | 0.27% | 2.1% |
| 40 | -0.34 | -0.09 | -0.69% | 0.27% | 2.1% |
| 60 | -0.34 | -0.08 | -0.67% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.33 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.32 | 0.31 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -0.52 | -0.99 | -0.52 | -0.99 | -0.52 | -0.99 |
| 2013 | 0.27 | -1.13 | -1.63 | -1.13 | -1.63 | -1.13 | -1.63 |
| 2014 | 0.37 | -0.51 | -0.94 | -0.51 | -0.94 | -0.51 | -0.94 |
| 2015 | 0.53 | 0.78 | 0.42 | 0.78 | 0.42 | 0.78 | 0.42 |
| 2016 | 0.50 | 1.68 | 1.37 | 1.68 | 1.37 | 1.68 | 1.37 |
| 2017 | 0.28 | -0.51 | -0.86 | -0.51 | -0.86 | -0.51 | -0.86 |
| 2018 | 0.34 | -0.03 | -0.37 | -0.03 | -0.37 | -0.03 | -0.37 |
| 2019 | 0.20 | -0.04 | -0.41 | -0.04 | -0.41 | -0.04 | -0.41 |
| 2020 | -0.48 | -1.45 | -1.67 | -1.45 | -1.67 | -1.45 | -1.67 |
| 2021 | 1.14 | 1.74 | 1.50 | 1.74 | 1.50 | 1.74 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: -1580% of the gross P&L (11% of the absolute contributions); top 10 names: 311%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.19% against 0.05%).
- Against the market: long side 0.10% a year (Sharpe 0.08), short side -0.08% (Sharpe -0.06; positive = its names lagged the market); long share 636%. Raw: long 7.98%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1656% | 0.80% | 0.79 | 0.32 |
| mid | -120% | -0.06% | -0.06 | 0.33 |
| high | -1436% | -0.70% | -0.77 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.060% | -124.5% | 2478 |
| UBNT@2011-10-14 | UI | 0.060% | 122.9% | 2307 |
| AMZN@2004-01-02 | AMZN | -0.045% | -92.2% | 2517 |
| TTD@2016-09-21 | TTD | 0.043% | 88.2% | 1070 |
| MANH@2004-01-02 | MANH | 0.040% | 83.1% | 2480 |
| EBIX@2004-01-02 | EBIX | 0.039% | 80.6% | 2465 |
| LULU@2007-07-30 | LULU | 0.037% | 77.2% | 2517 |
| ASF@2004-01-02 | NSP | 0.037% | 75.8% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.035% | 72.3% | 1342 |
| CDN@2004-01-02 | CDNS | -0.035% | -72.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00198 | 146.0% | 0.2888% | 59.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1768% | -36.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1571% | 32.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00144 | 101.1% | -0.1459% | -30.2% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00149 | 76.6% | 0.1139% | 23.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00114 | 98.0% | -0.1121% | -23.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00095 | 112.2% | -0.1065% | -22.0% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00145 | 72.9% | -0.1059% | -21.9% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00212 | -48.6% | -0.1033% | -21.3% |  |
| 2020-03-09 | PVAC@2016-12-28 | PVAC | 0.00203 | -48.9% | -0.0991% | -20.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.33 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **88,783**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
