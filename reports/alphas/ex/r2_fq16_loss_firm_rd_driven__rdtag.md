# r2_fq16_loss_firm_rd_driven__rdtag

Main score among loss firms that tag R&D only (without R&D the score is the loss itself).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 14% / 56% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 3.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 2.40% |
| daily turnover | 3.8% |
| cost-model cost a year | 3.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.42% / -1.38% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.64 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.59 |
| residual Sharpe after momentum and reversal | 0.55 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.88 |
| rank IC x 100 | 0.57 | 0.93 |
| IC t-stat | 3.15 | 4.44 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.81 |
| Sharpe, gross, best-net half-life | 0.51 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.55** | 0.08 | -0.13 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.53 | 0.06 | -0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | -0.08 | -0.00 | 0.06 | -0.10 | 0.03 | 0.08 | 0.03 | 0.06 | -0.05 | -0.11 | 0.06 | -0.03 | 0.04 | 0.05 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.50 | 2.42% | 0.62% | 4.9% |
| 2 | 0.37 | 0.49 | 2.42% | 0.54% | 4.3% |
| 5 | 0.34 | 0.46 | 2.22% | 0.52% | 4.1% |
| 10 | 0.31 | 0.43 | 2.03% | 0.51% | 4.0% |
| 20 | 0.29 | 0.41 | 1.89% | 0.50% | 4.0% |
| 40 | 0.38 | 0.49 | 2.36% | 0.49% | 3.9% |
| 60 | 0.39 | 0.51 | 2.40% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.58 | 0.59 | 0.57 | 0.55 | 0.56 | 0.55 | 0.53 | 0.49 | 0.48 | 0.46 | 0.47 | 0.46 | 0.42 | 0.44 | 0.45 | 0.47 | 0.48 | 0.51 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 1.20 | 1.10 | 0.91 | 0.82 | 1.20 | 1.10 |
| 2013 | -0.77 | -0.51 | -0.61 | -0.32 | -0.45 | -0.51 | -0.61 |
| 2014 | 0.88 | 0.01 | -0.11 | 0.50 | 0.37 | 0.01 | -0.11 |
| 2015 | -0.04 | 0.86 | 0.72 | 0.37 | 0.22 | 0.86 | 0.72 |
| 2016 | 0.54 | -0.29 | -0.44 | 0.46 | 0.31 | -0.29 | -0.44 |
| 2017 | -0.30 | -1.95 | -2.07 | -2.01 | -2.14 | -1.95 | -2.07 |
| 2018 | 2.30 | 2.95 | 2.80 | 2.78 | 2.61 | 2.95 | 2.80 |
| 2019 | 0.18 | -0.15 | -0.30 | -0.05 | -0.21 | -0.15 | -0.30 |
| 2020 | 0.51 | 1.34 | 1.20 | 0.80 | 0.63 | 1.34 | 1.20 |
| 2021 | 1.92 | 1.82 | 1.70 | 1.89 | 1.75 | 1.82 | 1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -13% of the gross P&L (14% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 3.90% against 3.14%).
- Against the market: long side 4.42% a year (Sharpe 0.51), short side -1.38% (Sharpe -0.16; positive = its names lagged the market); long share 145%. Raw: long 12.30%, short -9.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.00% | 0.23 | 0.41 |
| mid | 7% | 0.21% | 0.05 | 0.38 |
| high | 62% | 1.93% | 0.65 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 1.228% | 39.1% | 263 |
| ISIS@2004-01-02 | IONS | 0.634% | 20.2% | 1465 |
| ZOLT@2004-01-02 | ZOLT | -0.561% | -17.9% | 206 |
| HTI@2004-11-01 | HALO | 0.426% | 13.6% | 2121 |
| ITMN@2004-01-02 |  | -0.392% | -12.5% | 630 |
| AXSM@2015-11-19 | AXSM | 0.369% | 11.7% | 695 |
| SGEN@2004-01-02 | SGEN | 0.345% | 11.0% | 2476 |
| PCRX@2011-02-03 | PCRX | -0.298% | -9.5% | 1409 |
| VRTX@2004-01-02 | VRTX | 0.290% | 9.2% | 1469 |
| EXAS@2004-01-02 | EXAS | -0.287% | -9.1% | 2353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.12897 | 38.4% | -4.9574% | -15.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02045 | 199.7% | 4.0839% | 13.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01532 | 168.1% | -2.5757% | -8.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01504 | 170.8% | -2.5689% | -8.2% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.18160 | 13.7% | 2.4849% | 7.9% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.04272 | 54.5% | -2.3263% | -7.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02288 | 97.6% | -2.2342% | -7.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00685 | 295.4% | -2.0231% | -6.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01491 | 130.4% | 1.9449% | 6.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00762 | 230.9% | 1.7602% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -13% of the gross P&L (13% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 3.70% against 3.29%).
- Against the market: long side 4.68% a year (Sharpe 0.52), short side -1.50% (Sharpe -0.16; positive = its names lagged the market); long share 147%. Raw: long 12.56%, short -9.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.06% | 0.22 | 0.42 |
| mid | 12% | 0.39% | 0.10 | 0.37 |
| high | 56% | 1.84% | 0.61 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.959% | 29.2% | 137 |
| ZOLT@2004-01-02 | ZOLT | -0.741% | -22.5% | 86 |
| ISIS@2004-01-02 | IONS | 0.560% | 17.0% | 897 |
| HTI@2004-11-01 | HALO | 0.430% | 13.1% | 1748 |
| VRTX@2004-01-02 | VRTX | 0.424% | 12.9% | 1109 |
| SGEN@2004-01-02 | SGEN | 0.378% | 11.5% | 2412 |
| ITMN@2004-01-02 |  | -0.374% | -11.4% | 630 |
| AXSM@2015-11-19 | AXSM | 0.331% | 10.1% | 695 |
| CIEN@2004-01-02 | CIEN | 0.324% | 9.9% | 548 |
| EXAS@2004-01-02 | EXAS | -0.296% | -9.0% | 2196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.15978 | 38.4% | -6.1416% | -18.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02309 | 199.7% | 4.6123% | 14.0% |  |
| 2012-02-15 | ALNY@2004-05-28 | ALNY | 0.18247 | 14.3% | 2.6091% | 7.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01496 | 170.8% | -2.5555% | -7.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02513 | 97.6% | -2.4530% | -7.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01838 | 130.4% | 2.3969% | 7.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01407 | 168.1% | -2.3648% | -7.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.04134 | 54.5% | -2.2512% | -6.9% |  |
| 2012-02-14 | ALNY@2004-05-28 | ALNY | 0.18085 | -11.4% | -2.0581% | -6.3% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.13521 | 13.7% | 1.8502% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | 0.69 | 1.81 |

## Trials

Trials in this window, every evaluation counted: **29,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
