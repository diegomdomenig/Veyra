# r2_fq16_loss_firm_rd_driven__resid_rd

Main score residualised on R&D / average assets among loss firms: profit before R&D at the same R&D intensity.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.86 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 13% / 35% |
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.54 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 4.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.67 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 2.99% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.21% / 0.43% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.71 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.74 | 0.61 |
| residual Sharpe after momentum and reversal | 0.86 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.95 |
| rank IC x 100 | 0.66 | 1.03 |
| IC t-stat | 4.54 | 5.75 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.85 |
| Sharpe, gross, best-net half-life | 0.83 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.59 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.86** | 0.08 | -0.09 | 0.01 |
| unsmoothed (h0) | 0.74 | 0.76 | 0.07 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | -0.11 | 0.02 | 0.04 | -0.10 | 0.06 | 0.08 | 0.01 | 0.11 | -0.05 | -0.04 | 0.13 | 0.00 | 0.04 | 0.06 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.74 | 2.68% | 0.62% | 5.0% |
| 2 | 0.58 | 0.75 | 2.79% | 0.53% | 4.2% |
| 5 | 0.58 | 0.74 | 2.73% | 0.51% | 4.0% |
| 10 | 0.56 | 0.71 | 2.64% | 0.49% | 3.9% |
| 20 | 0.54 | 0.70 | 2.54% | 0.48% | 3.8% |
| 40 | 0.64 | 0.79 | 2.92% | 0.47% | 3.7% |
| 60 | 0.67 | 0.83 | 2.99% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.68 | 0.69 | 0.67 | 0.66 | 0.65 | 0.65 | 0.64 | 0.63 | 0.63 | 0.63 | 0.62 | 0.62 | 0.59 | 0.58 | 0.61 | 0.62 | 0.61 | 0.65 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 1.25 | 1.11 | 0.71 | 0.54 | 1.25 | 1.11 |
| 2013 | -0.22 | 0.52 | 0.37 | 0.30 | 0.12 | 0.52 | 0.37 |
| 2014 | 1.17 | 0.32 | 0.17 | 0.89 | 0.72 | 0.32 | 0.17 |
| 2015 | 0.11 | 0.64 | 0.46 | 0.50 | 0.30 | 0.64 | 0.46 |
| 2016 | 0.30 | -0.08 | -0.28 | 0.40 | 0.18 | -0.08 | -0.28 |
| 2017 | -0.17 | -1.78 | -1.93 | -1.69 | -1.87 | -1.78 | -1.93 |
| 2018 | 1.99 | 2.75 | 2.58 | 2.47 | 2.28 | 2.75 | 2.58 |
| 2019 | 0.40 | 0.10 | -0.07 | 0.26 | 0.07 | 0.10 | -0.07 |
| 2020 | 0.79 | 1.96 | 1.79 | 1.37 | 1.17 | 1.96 | 1.79 |
| 2021 | 1.87 | 2.40 | 2.24 | 2.29 | 2.11 | 2.40 | 2.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: 19% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 4.14% against 3.70%).
- Against the market: long side 3.21% a year (Sharpe 0.49), short side 0.43% (Sharpe 0.06; positive = its names lagged the market); long share 88%. Raw: long 11.07%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.38% | 0.45 | 0.40 |
| mid | 26% | 0.95% | 0.30 | 0.36 |
| high | 37% | 1.37% | 0.64 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.426% | 11.5% | 263 |
| ISIS@2004-01-02 | IONS | 0.304% | 8.2% | 2117 |
| HTI@2004-11-01 | HALO | 0.293% | 7.9% | 2121 |
| AXSM@2015-11-19 | AXSM | 0.261% | 7.0% | 695 |
| ITMN@2004-01-02 |  | -0.230% | -6.2% | 630 |
| SGEN@2004-01-02 | SGEN | 0.213% | 5.8% | 2476 |
| CRM@2004-06-23 | CRM | 0.205% | 5.5% | 1283 |
| DYAX@2004-01-02 |  | 0.199% | 5.4% | 544 |
| PCRX@2011-02-03 | PCRX | -0.199% | -5.4% | 1409 |
| EXAS@2004-01-02 | EXAS | -0.192% | -5.2% | 2354 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01290 | 199.7% | 2.5764% | 7.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01914 | 97.6% | -1.8684% | -5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01052 | 168.1% | -1.7690% | -4.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00912 | 170.8% | -1.5574% | -4.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01149 | 130.4% | 1.4984% | 4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00633 | 230.9% | 1.4614% | 4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00476 | 295.4% | -1.4063% | -3.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02269 | 54.5% | -1.2352% | -3.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01154 | 92.4% | 1.0669% | 2.9% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.11687 | 8.6% | -1.0104% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 13% of the gross P&L (13% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.81% against 3.55%).
- Against the market: long side 3.38% a year (Sharpe 0.49), short side 0.09% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 11.24%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.62% | 0.50 | 0.41 |
| mid | 22% | 0.79% | 0.24 | 0.36 |
| high | 32% | 1.14% | 0.50 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.375% | 10.6% | 137 |
| HTI@2004-11-01 | HALO | 0.298% | 8.4% | 1748 |
| ALNY@2004-05-28 | ALNY | -0.269% | -7.6% | 2514 |
| SGEN@2004-01-02 | SGEN | 0.254% | 7.2% | 2412 |
| ISIS@2004-01-02 | IONS | 0.243% | 6.8% | 1798 |
| AXSM@2015-11-19 | AXSM | 0.241% | 6.8% | 695 |
| ITMN@2004-01-02 |  | -0.233% | -6.6% | 630 |
| DYAX@2004-01-02 |  | 0.228% | 6.4% | 544 |
| VRTX@2004-01-02 | VRTX | 0.212% | 6.0% | 1109 |
| EXAS@2004-01-02 | EXAS | -0.205% | -5.8% | 2232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01353 | 199.7% | 2.7023% | 7.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02126 | 97.6% | -2.0760% | -5.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01407 | 130.4% | 1.8347% | 5.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01038 | 168.1% | -1.7448% | -4.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00944 | 170.8% | -1.6127% | -4.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00642 | 230.9% | 1.4814% | 4.2% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02424 | 54.5% | -1.3199% | -3.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01415 | 92.4% | 1.3077% | 3.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01223 | 95.9% | 1.1735% | 3.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00356 | 295.4% | -1.0524% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 0.41 | 1.04 |

## Trials

Trials in this window, every evaluation counted: **51,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
