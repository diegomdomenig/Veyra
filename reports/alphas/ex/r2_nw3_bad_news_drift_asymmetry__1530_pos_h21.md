# r2_nw3_bad_news_drift_asymmetry__1530_pos_h21

[1530] __1530_pos held 21 sessions.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.49 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -204% / 20% / -19% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 0.92% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.63 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.46 | 0.42 |
| residual Sharpe after momentum and reversal | 0.49 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.59 |
| rank IC x 100 | 0.07 | 0.00 |
| IC t-stat | 0.52 | 0.02 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.26 |
| Sharpe, gross, best-net half-life | 0.61 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.16 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.62 | **0.49** | -0.03 | 0.10 | 0.06 |
| unsmoothed (h0) | 0.46 | 0.27 | -0.03 | 0.15 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.32 | 0.08 | -0.02 | -0.07 | 0.06 | -0.07 | -0.19 | -0.03 | -0.20 | 0.04 | 0.12 | 0.09 | 0.06 | -0.03 | 0.16 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.46 | -0.90% | 1.51% | 12.0% |
| 2 | -0.21 | 0.55 | -0.36% | 1.06% | 8.4% |
| 5 | -0.08 | 0.62 | -0.13% | 0.91% | 7.2% |
| 10 | -0.03 | 0.61 | -0.05% | 0.75% | 6.0% |
| 20 | -0.05 | 0.52 | -0.07% | 0.58% | 4.6% |
| 40 | -0.08 | 0.40 | -0.12% | 0.45% | 3.6% |
| 60 | -0.10 | 0.34 | -0.14% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.06 | 0.09 | 0.12 | 0.13 | 0.12 | 0.09 | 0.09 | 0.06 | 0.07 | 0.05 | 0.04 | 0.01 | 0.03 | 0.00 | -0.01 | 0.02 | 0.02 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.22 | -0.58 | 0.60 | -0.47 | 0.25 | -0.46 |
| 2013 | -0.28 | 0.28 | -0.59 | 0.72 | -0.60 | -0.10 | -0.90 |
| 2014 | 0.27 | 1.58 | 0.73 | 3.03 | 1.82 | 0.68 | -0.08 |
| 2015 | 0.09 | 0.60 | -0.17 | 0.34 | -0.70 | 0.57 | -0.13 |
| 2016 | -0.28 | 1.24 | 0.55 | 0.96 | 0.04 | 1.31 | 0.71 |
| 2017 | 0.64 | 0.92 | 0.14 | 0.45 | -0.71 | 1.20 | 0.49 |
| 2018 | 0.33 | 0.54 | -0.22 | 0.27 | -0.77 | 0.50 | -0.19 |
| 2019 | 0.04 | -0.34 | -1.05 | -0.61 | -1.56 | -0.35 | -1.02 |
| 2020 | 0.44 | 1.54 | 1.04 | 0.21 | -0.45 | 2.10 | 1.61 |
| 2021 | -0.47 | -0.51 | -1.13 | -0.32 | -1.11 | -0.64 | -1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.62

- Top 1% of name-days: -204% of the gross P&L (20% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.96% against 1.03%).
- Against the market: long side 0.07% a year (Sharpe 0.06), short side 0.93% (Sharpe 0.51; positive = its names lagged the market); long share 7%. Raw: long 7.94%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -18% | -0.19% | -0.23 | 0.23 |
| mid | 83% | 0.85% | 0.82 | 0.32 |
| high | 36% | 0.37% | 0.34 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.104% | -10.1% | 2517 |
| IMMU@2004-01-02 |  | -0.077% | -7.5% | 926 |
| MRNA@2018-12-07 | MRNA | -0.069% | -6.7% | 525 |
| ARWR@2004-09-03 | ARWR | 0.059% | 5.7% | 1429 |
| SSYS@2004-01-02 | SSYS | -0.058% | -5.6% | 2517 |
| ADNT@2016-10-31 | ADNT | 0.054% | 5.3% | 1048 |
| MDR@2004-01-02 | MDR | 0.053% | 5.2% | 1576 |
| INSY@2013-05-02 | INSY | -0.049% | -4.7% | 1176 |
| OMER@2009-10-08 | OMER | -0.048% | -4.7% | 1742 |
| PAH@2014-01-23 | ESI | 0.045% | 4.4% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00380 | 98.0% | -0.3726% | -3.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00352 | 103.9% | -0.3655% | -3.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00321 | 103.9% | -0.3336% | -3.2% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00432 | 70.0% | -0.3026% | -2.9% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00490 | 56.9% | -0.2793% | -2.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00462 | 55.7% | -0.2574% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00084 | 295.4% | 0.2486% | 2.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00372 | 64.4% | -0.2394% | -2.3% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | -0.00362 | -61.1% | 0.2215% | 2.2% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00513 | -42.8% | 0.2195% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -347% of the gross P&L (23% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.97% against 0.86%).
- Against the market: long side 0.06% a year (Sharpe 0.05), short side 0.77% (Sharpe 0.37; positive = its names lagged the market); long share 7%. Raw: long 7.93%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.27% | -0.28 | 0.23 |
| mid | 99% | 0.85% | 0.73 | 0.31 |
| high | 33% | 0.28% | 0.23 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.130% | -15.2% | 2517 |
| RETA@2016-05-26 | RETA | -0.089% | -10.4% | 838 |
| IMMU@2004-01-02 |  | -0.086% | -10.0% | 926 |
| OMER@2009-10-08 | OMER | -0.076% | -8.8% | 1742 |
| SSYS@2004-01-02 | SSYS | -0.073% | -8.5% | 2517 |
| AMC@2013-12-18 | AMC | -0.064% | -7.5% | 1491 |
| CIR@2004-01-02 | CIR | -0.059% | -6.9% | 2454 |
| NKTR@2004-01-02 | NKTR | 0.057% | 6.6% | 2517 |
| INSY@2013-05-02 | INSY | -0.056% | -6.6% | 1176 |
| RCII@2004-01-02 | RCII | -0.056% | -6.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00437 | 103.9% | -0.4538% | -5.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00427 | 95.2% | -0.4063% | -4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00298 | 134.8% | -0.4015% | -4.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00364 | 103.9% | -0.3783% | -4.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00564 | 62.5% | -0.3526% | -4.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00285 | 121.7% | -0.3465% | -4.0% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00477 | 72.0% | -0.3435% | -4.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00350 | 98.0% | -0.3427% | -4.0% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00562 | 57.0% | -0.3204% | -3.7% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00587 | 54.5% | -0.3199% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.03 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **35,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
