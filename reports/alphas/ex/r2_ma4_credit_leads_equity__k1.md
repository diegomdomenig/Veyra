# r2_ma4_credit_leads_equity__k1

Credit leads equity: stocks' within-industry exposure to the market-purged credit return (HYG - IEF) times the credit shock: IMP_orth(CRD; 1).

Family MA, catalogue idea MA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.21 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 14% / 17% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -1.34 |
| Sharpe, net of the cost model ($100M) | -3.68 |
| annual return, net of 5 bps | -2.20% |
| daily turnover | 19.6% |
| cost-model cost a year | 7.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / -0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.11 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.17 | 0.00 |
| residual Sharpe after momentum and reversal | 0.21 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.12 |
| rank IC x 100 | 0.05 | 0.03 |
| IC t-stat | 0.43 | 0.15 |
| P&L t-stat, gross, unsmoothed | 0.52 | 0.00 |
| Sharpe, gross, best-net half-life | 0.27 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.11 | -0.77 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.21** | 0.16 | -0.04 | 0.14 |
| unsmoothed (h0) | 0.17 | 0.26 | 0.03 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | 0.07 | 0.00 | 0.06 | -0.07 | 0.31 | 0.08 | 0.28 | -0.01 | -0.19 | -0.29 | -0.21 | -0.28 | 0.21 | 0.23 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.00 | 0.17 | -12.80% | 12.89% | 102.3% |
| 2 | -4.26 | 0.09 | -9.53% | 9.47% | 75.2% |
| 5 | -3.13 | 0.10 | -6.46% | 6.41% | 50.8% |
| 10 | -2.40 | 0.09 | -4.82% | 4.75% | 37.7% |
| 20 | -1.94 | 0.04 | -3.78% | 3.60% | 28.6% |
| 40 | -1.44 | 0.19 | -2.81% | 2.93% | 23.3% |
| 60 | -1.11 | 0.27 | -2.20% | 2.47% | 19.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.01 | -0.01 | 0.05 | -0.01 | -0.14 | 0.05 | 0.10 | -0.06 | 0.14 | -0.14 | -0.17 | -0.01 | 0.02 | -0.10 | -0.10 | 0.04 | -0.04 | -0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.55 | -0.81 | -3.96 | -2.62 | -12.41 | -0.81 | -3.96 |
| 2013 | 0.07 | 0.41 | -2.47 | 0.41 | -10.95 | 0.41 | -2.47 |
| 2014 | 0.51 | 1.44 | -0.03 | 1.95 | -7.73 | 1.44 | -0.03 |
| 2015 | -0.36 | 0.88 | 0.05 | -0.68 | -5.41 | 0.88 | 0.05 |
| 2016 | -0.66 | -0.39 | -1.35 | -0.97 | -5.76 | -0.39 | -1.35 |
| 2017 | 0.32 | 1.19 | 0.24 | 0.83 | -8.30 | 1.19 | 0.24 |
| 2018 | 0.30 | -0.35 | -2.37 | 0.76 | -7.43 | -0.35 | -2.37 |
| 2019 | 0.37 | 0.71 | -0.52 | 0.47 | -6.26 | 0.71 | -0.52 |
| 2020 | 0.19 | 0.85 | 0.09 | 0.70 | -2.69 | 0.85 | 0.09 |
| 2021 | 0.31 | -0.56 | -2.49 | 1.12 | -5.14 | -0.56 | -2.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: 66% of the gross P&L (14% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.52% against 0.53%).
- Against the market: long side 0.70% a year (Sharpe 0.60), short side -0.17% (Sharpe -0.12; positive = its names lagged the market); long share 131%. Raw: long 8.56%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.36% | 0.36 | 0.32 |
| mid | -10% | -0.05% | -0.05 | 0.33 |
| high | 41% | 0.22% | 0.19 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NET@2019-09-13 | NET | 0.058% | 10.9% | 18 |
| ICHR@2016-12-09 | ICHR | 0.054% | 10.2% | 711 |
| MRNA@2018-12-07 | MRNA | -0.052% | -9.9% | 207 |
| GTE@2008-04-08 | GTE | -0.051% | -9.7% | 466 |
| EXPR@2010-05-13 | EXPR | -0.051% | -9.7% | 1696 |
| AR@2013-10-10 | AR | -0.050% | -9.5% | 1150 |
| AMC@2013-12-18 | AMC | 0.050% | 9.5% | 1173 |
| NLS@2004-01-02 | NLS | 0.045% | 8.6% | 793 |
| AMKR@2004-01-02 | AMKR | 0.045% | 8.5% | 1912 |
| APPY@2007-08-28 | RIOT | 0.043% | 8.2% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01506 | -41.2% | 0.6204% | 11.8% |  |
| 2021-03-11 | MRNA@2018-12-07 | MRNA | -0.04386 | 8.3% | -0.3624% | -6.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00253 | 134.8% | -0.3407% | -6.5% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.01217 | 27.4% | -0.3333% | -6.3% |  |
| 2019-03-11 | ICHR@2016-12-09 | ICHR | 0.04286 | 7.2% | 0.3103% | 5.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00211 | 145.0% | 0.3059% | 5.8% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | -0.02725 | -11.1% | 0.3036% | 5.8% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00399 | 72.5% | 0.2897% | 5.5% |  |
| 2012-05-08 | SWB@2004-01-02 | SWHC | 0.01909 | -14.7% | -0.2804% | -5.3% |  |
| 2015-11-05 | SFM@2013-08-01 | SFM | 0.01747 | 15.7% | 0.2750% | 5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -1% of the gross P&L (11% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.42% against 0.34%).
- Against the market: long side 0.83% a year (Sharpe 0.63), short side -0.48% (Sharpe -0.37; positive = its names lagged the market); long share 240%. Raw: long 8.71%, short -8.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.04% | -0.05 | 0.31 |
| mid | -28% | -0.09% | -0.10 | 0.33 |
| high | 139% | 0.47% | 0.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | 0.037% | 10.8% | 1257 |
| SM@2004-01-02 | SM | -0.033% | -9.7% | 2307 |
| ESPR@2013-06-26 | ESPR | -0.032% | -9.3% | 1446 |
| NVDA@2004-01-02 | NVDA | 0.031% | 9.0% | 2517 |
| CEMP@2012-02-03 | CEMP | -0.031% | -9.0% | 166 |
| ASPS@2009-08-10 | ASPS | 0.029% | 8.4% | 1909 |
| GDOT@2010-07-22 | GDOT | -0.027% | -8.0% | 2307 |
| OFG@2004-01-02 | OFG | 0.025% | 7.4% | 2517 |
| LORL@2005-12-08 | LORL | 0.025% | 7.2% | 2390 |
| PVAC@2016-12-28 | PVAC | -0.023% | -6.6% | 122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | GME@2004-01-02 | GME | -0.00189 | 92.7% | -0.1754% | -5.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00195 | 88.3% | -0.1719% | -5.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1627% | -4.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00187 | -84.5% | -0.1585% | -4.7% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1369% | 4.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00157 | -86.4% | 0.1358% | 4.0% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00130 | 91.1% | 0.1189% | 3.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1188% | -3.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00080 | 146.0% | -0.1164% | -3.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00151 | 73.9% | 0.1115% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.03 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **14,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
