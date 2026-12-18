# r2_fq16_loss_firm_rd_driven__share_rdtag

__share among loss firms that tag R&D only.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 13% / 33% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 2.73% |
| daily turnover | 3.8% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.13% / -0.74% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.63 | 0.60 |
| residual Sharpe after momentum and reversal | 0.69 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.86 |
| rank IC x 100 | 0.53 | 0.88 |
| IC t-stat | 3.03 | 4.35 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.81 |
| Sharpe, gross, best-net half-life | 0.64 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.69** | 0.08 | -0.13 | 0.01 |
| unsmoothed (h0) | 0.63 | 0.67 | 0.05 | -0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.10 | -0.09 | -0.00 | 0.06 | -0.15 | 0.04 | 0.09 | 0.05 | 0.07 | -0.06 | -0.12 | 0.08 | -0.09 | 0.07 | 0.07 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.63 | 2.77% | 0.62% | 4.9% |
| 2 | 0.48 | 0.62 | 2.75% | 0.54% | 4.3% |
| 5 | 0.47 | 0.60 | 2.64% | 0.52% | 4.1% |
| 10 | 0.44 | 0.58 | 2.51% | 0.50% | 4.0% |
| 20 | 0.42 | 0.55 | 2.36% | 0.49% | 3.9% |
| 40 | 0.49 | 0.62 | 2.71% | 0.48% | 3.8% |
| 60 | 0.50 | 0.64 | 2.73% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.52 | 0.52 | 0.49 | 0.48 | 0.49 | 0.49 | 0.47 | 0.46 | 0.45 | 0.43 | 0.44 | 0.41 | 0.41 | 0.43 | 0.43 | 0.47 | 0.48 | 0.52 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.05 | 1.90 | 1.79 | 1.91 | 1.78 | 1.90 | 1.79 |
| 2013 | -1.01 | -1.41 | -1.54 | -0.95 | -1.10 | -1.41 | -1.54 |
| 2014 | 0.95 | 0.59 | 0.47 | 1.00 | 0.86 | 0.59 | 0.47 |
| 2015 | -0.31 | 0.94 | 0.79 | 0.37 | 0.20 | 0.94 | 0.79 |
| 2016 | 0.65 | -0.00 | -0.15 | 0.74 | 0.59 | -0.00 | -0.15 |
| 2017 | 0.18 | -0.92 | -1.04 | -1.09 | -1.24 | -0.92 | -1.04 |
| 2018 | 1.77 | 2.23 | 2.07 | 2.18 | 1.99 | 2.23 | 2.07 |
| 2019 | -0.15 | 0.22 | 0.06 | -0.21 | -0.38 | 0.22 | 0.06 |
| 2020 | 0.48 | 1.12 | 0.97 | 0.73 | 0.56 | 1.12 | 0.97 |
| 2021 | 1.75 | 1.43 | 1.30 | 1.30 | 1.14 | 1.43 | 1.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: 14% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 3.93% against 3.46%).
- Against the market: long side 4.13% a year (Sharpe 0.56), short side -0.74% (Sharpe -0.10; positive = its names lagged the market); long share 122%. Raw: long 11.99%, short -8.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.72% | 0.47 | 0.42 |
| mid | -3% | -0.12% | -0.03 | 0.36 |
| high | 53% | 1.85% | 0.71 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.955% | 27.6% | 263 |
| ISIS@2004-01-02 | IONS | 0.686% | 19.8% | 1465 |
| ITMN@2004-01-02 |  | -0.302% | -8.8% | 630 |
| HTI@2004-11-01 | HALO | 0.287% | 8.3% | 2121 |
| FLGT@2016-09-29 | FLGT | 0.279% | 8.1% | 208 |
| PCRX@2011-02-03 | PCRX | -0.262% | -7.6% | 1409 |
| REGI@2012-01-19 | REGI | -0.254% | -7.4% | 795 |
| STRP@2013-08-01 |  | -0.251% | -7.3% | 345 |
| EXAS@2004-01-02 | EXAS | -0.245% | -7.1% | 2353 |
| BMRN@2004-01-02 | BMRN | 0.235% | 6.8% | 2469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01249 | 199.7% | 2.4955% | 7.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02035 | 97.6% | -1.9865% | -5.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01149 | 170.8% | -1.9621% | -5.7% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.14201 | 13.7% | 1.9432% | 5.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03496 | 54.5% | -1.9035% | -5.5% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.21003 | 8.6% | -1.8159% | -5.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01278 | 130.4% | 1.6673% | 4.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00964 | 168.1% | -1.6203% | -4.7% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.03127 | -49.8% | -1.5561% | -4.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01606 | 92.4% | 1.4841% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 2% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 4.00% against 3.64%).
- Against the market: long side 4.38% a year (Sharpe 0.58), short side -0.82% (Sharpe -0.10; positive = its names lagged the market); long share 123%. Raw: long 12.24%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 1.79% | 0.45 | 0.43 |
| mid | 0% | 0.02% | 0.00 | 0.36 |
| high | 50% | 1.83% | 0.67 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.758% | 20.8% | 137 |
| ISIS@2004-01-02 | IONS | 0.558% | 15.3% | 897 |
| ITMN@2004-01-02 |  | -0.317% | -8.7% | 630 |
| CKP@2004-01-02 |  | -0.294% | -8.1% | 443 |
| HTI@2004-11-01 | HALO | 0.289% | 8.0% | 1748 |
| PCRX@2011-02-03 | PCRX | -0.288% | -7.9% | 1152 |
| EXAS@2004-01-02 | EXAS | -0.282% | -7.8% | 2196 |
| SPWRA@2008-09-30 | SPWR | -0.276% | -7.6% | 1609 |
| BMRN@2004-01-02 | BMRN | 0.276% | 7.6% | 2349 |
| DYAX@2004-01-02 |  | 0.258% | 7.1% | 544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01291 | 199.7% | 2.5786% | 7.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01278 | 170.8% | -2.1820% | -6.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01652 | 130.4% | 2.1549% | 5.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02091 | 97.6% | -2.0413% | -5.6% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03554 | 54.5% | -1.9349% | -5.3% |  |
| 2012-02-15 | ALNY@2004-05-28 | ALNY | 0.13530 | 14.3% | 1.9346% | 5.3% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.04529 | 38.4% | -1.7408% | -4.8% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.18654 | 8.6% | -1.6128% | -4.4% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.11568 | 13.7% | 1.5829% | 4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00929 | 168.1% | -1.5616% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.50 | 2.10 |

## Trials

Trials in this window, every evaluation counted: **29,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
