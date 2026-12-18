# r2_ma15_overnight_macro_gap__big

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: main only on sessions whose overnight shocks are large (root-mean-square of the five standardised shocks > 1); flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -14% / 13% / 15% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 6.1% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.17% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.09 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.24 | -0.05 |
| residual Sharpe after momentum and reversal | 0.11 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.11 |
| rank IC x 100 | -0.15 | -0.06 |
| IC t-stat | -0.96 | -0.28 |
| P&L t-stat, gross, unsmoothed | -0.90 | -0.18 |
| Sharpe, gross, best-net half-life | 0.27 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.11** | 0.25 | -0.02 | 0.29 |
| unsmoothed (h0) | -0.24 | -0.24 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.25 | 0.03 | -0.02 | 0.08 | -0.05 | 0.45 | 0.03 | 0.34 | 0.05 | -0.28 | -0.38 | -0.24 | -0.29 | 0.25 | 0.37 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.37 | -0.24 | -7.61% | 7.20% | 57.2% |
| 2 | -2.61 | -0.14 | -4.83% | 4.37% | 34.7% |
| 5 | -1.54 | -0.08 | -3.02% | 2.63% | 20.8% |
| 10 | -1.10 | -0.11 | -2.19% | 1.72% | 13.6% |
| 20 | -0.66 | 0.04 | -1.37% | 1.21% | 9.6% |
| 40 | -0.37 | 0.17 | -0.79% | 0.89% | 7.1% |
| 60 | -0.21 | 0.27 | -0.45% | 0.77% | 6.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.11 | 0.02 | 0.09 | -0.00 | -0.11 | 0.34 | 0.07 | -0.00 | 0.08 | -0.06 | 0.08 | 0.03 | 0.12 | 0.03 | 0.10 | -0.18 | -0.51 | -0.22 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.49 | -0.29 | 1.23 | -7.48 | 0.49 | -0.29 |
| 2013 | -0.00 | 0.22 | -0.62 | -0.10 | -11.73 | 0.22 | -0.62 |
| 2014 | 0.03 | 0.95 | 0.22 | -0.42 | -9.24 | 0.95 | 0.22 |
| 2015 | 0.08 | 1.43 | 1.06 | 0.13 | -5.27 | 1.43 | 1.06 |
| 2016 | -0.98 | -0.87 | -1.17 | -1.04 | -4.78 | -0.87 | -1.17 |
| 2017 | -1.09 | 0.73 | 0.04 | -1.80 | -8.80 | 0.73 | 0.04 |
| 2018 | 0.05 | 1.00 | -0.13 | -0.91 | -8.85 | 1.00 | -0.13 |
| 2019 | -0.49 | 0.51 | -0.05 | -1.04 | -6.25 | 0.51 | -0.05 |
| 2020 | 0.68 | 0.08 | -0.25 | 1.05 | -2.08 | 0.08 | -0.25 |
| 2021 | -0.57 | -0.37 | -0.84 | -0.62 | -4.84 | -0.37 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -14% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.59% against 0.58%).
- Against the market: long side 0.74% a year (Sharpe 0.60), short side -0.17% (Sharpe -0.11; positive = its names lagged the market); long share 130%. Raw: long 8.61%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.05% | 0.06 | 0.30 |
| mid | 55% | 0.32% | 0.31 | 0.33 |
| high | 36% | 0.21% | 0.17 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AR@2013-10-10 | AR | 0.078% | 13.5% | 1149 |
| GME@2004-01-02 | GME | -0.058% | -10.0% | 2285 |
| BCRX@2004-01-02 | BCRX | -0.046% | -7.9% | 973 |
| NTLA@2016-05-06 | NTLA | 0.042% | 7.3% | 729 |
| BANF@2004-01-05 | BANF | -0.041% | -7.1% | 442 |
| CDE@2004-01-02 | CDE | 0.038% | 6.7% | 1968 |
| FCEL@2004-01-02 | FCEL | -0.037% | -6.4% | 273 |
| RRC@2004-01-02 | RRC | 0.037% | 6.3% | 2328 |
| TSRO@2012-06-28 |  | 0.035% | 6.1% | 1089 |
| UCTT@2004-03-25 | UCTT | 0.035% | 6.1% | 1182 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-08 | CLNE@2007-05-25 | CLNE | 0.00991 | 37.8% | 0.3743% | 6.5% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.00852 | -41.2% | 0.3509% | 6.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00213 | 103.9% | -0.2214% | -3.8% |  |
| 2020-06-08 | RRC@2004-01-02 | RRC | 0.01000 | 21.9% | 0.2185% | 3.8% |  |
| 2021-12-21 | PTEN@2004-01-02 | PTEN | 0.01658 | 12.7% | 0.2100% | 3.6% |  |
| 2017-12-04 | ESIO@2004-01-02 | ESIO | -0.02018 | -9.1% | 0.1827% | 3.2% |  |
| 2012-11-07 | JRCC@2005-01-25 | JRCC | 0.00607 | -30.0% | -0.1820% | -3.2% |  |
| 2021-02-04 | AMC@2013-12-18 | AMC | -0.00844 | -21.0% | 0.1769% | 3.1% |  |
| 2017-08-09 | ODP@2004-01-02 | ODP | -0.00654 | -25.9% | 0.1691% | 2.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00154 | 108.0% | 0.1662% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: -34% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.29% against -0.32%).
- Against the market: long side -0.07% a year (Sharpe -0.08), short side -0.25% (Sharpe -0.30; positive = its names lagged the market); long share 22%. Raw: long 2.32%, short -2.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | -0.48% | -0.86 | 0.10 |
| mid | -22% | 0.07% | 0.10 | 0.11 |
| high | -27% | 0.09% | 0.12 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.029% | 9.1% | 793 |
| CAKE@2004-01-02 | CAKE | 0.023% | -7.1% | 858 |
| FD@2004-01-02 | M | 0.021% | -6.5% | 841 |
| IMMU@2004-01-02 | IMMU | 0.018% | -5.6% | 236 |
| LNC@2004-01-02 | LNC | 0.018% | -5.5% | 858 |
| SEM@2009-09-25 | SEM | 0.018% | -5.4% | 725 |
| PETQ@2017-07-21 | PETQ | -0.017% | 5.3% | 164 |
| RRR@2016-04-27 | RRR | -0.017% | 5.3% | 298 |
| CVNA@2017-04-28 | CVNA | -0.017% | 5.3% | 191 |
| OII@2004-01-02 | OII | -0.017% | 5.3% | 735 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1599% | -4.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00063 | 230.9% | -0.1462% | 4.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00113 | 99.8% | 0.1127% | -3.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00092 | 108.0% | -0.0990% | 3.0% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00156 | -61.3% | -0.0954% | 2.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00137 | 65.2% | 0.0895% | -2.8% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00106 | 76.2% | 0.0809% | -2.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00133 | -60.0% | 0.0798% | -2.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00123 | -64.1% | -0.0791% | 2.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00049 | 146.0% | 0.0720% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.08 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **24,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
