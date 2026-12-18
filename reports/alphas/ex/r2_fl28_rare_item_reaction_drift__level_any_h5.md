# r2_fl28_rare_item_reaction_drift__level_any_h5

FL28 rarity level with the filing effect: u - 1 summed over non-earnings 8-Ks, u the rank of the filing's item surprisal for the firm among the prior 231 sessions' filings; held sessions t0+1 .. t0+5.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.44** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.45 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.38 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 14% / -12% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.78 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 1.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.20 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.74 | 0.63 |
| residual Sharpe after momentum and reversal | 1.45 | 1.32 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.15 |
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 1.53 | 1.65 |
| P&L t-stat, gross, unsmoothed | 2.37 | 2.11 |
| Sharpe, gross, best-net half-life | 1.33 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.44 | **1.45** | 0.08 | -0.02 | 0.09 |
| unsmoothed (h0) | 0.74 | 0.71 | 0.02 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.19 | 0.09 | -0.08 | -0.11 | 0.35 | 0.08 | 0.31 | -0.04 | -0.24 | -0.27 | -0.20 | -0.36 | 0.20 | 0.29 | 1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | 0.74 | -3.39% | 4.08% | 32.4% |
| 2 | -1.76 | 0.93 | -2.08% | 2.93% | 23.2% |
| 5 | -0.81 | 1.17 | -0.95% | 2.07% | 16.5% |
| 10 | -0.06 | 1.35 | -0.08% | 1.49% | 11.8% |
| 20 | 0.48 | 1.44 | 0.64% | 1.03% | 8.2% |
| 40 | 0.74 | 1.40 | 1.06% | 0.70% | 5.6% |
| 60 | 0.78 | 1.33 | 1.18% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.09 | 0.07 | 0.05 | 0.05 | 0.10 | 0.05 | 0.05 | 0.05 | -0.04 | -0.03 | -0.05 | 0.04 | 0.06 | 0.08 | 0.08 | 0.08 | 0.09 | 0.11 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.34 | -0.76 | -0.63 | -4.25 | 0.25 | -0.39 |
| 2013 | -0.22 | 2.05 | 0.73 | 1.05 | -3.20 | 1.35 | 0.59 |
| 2014 | 0.64 | 1.20 | 0.05 | 1.21 | -2.79 | 1.16 | 0.53 |
| 2015 | 0.53 | 2.15 | 1.05 | 1.19 | -2.46 | 1.91 | 1.30 |
| 2016 | 0.21 | 0.97 | -0.06 | 0.25 | -3.80 | 0.97 | 0.38 |
| 2017 | -0.35 | 2.25 | 1.04 | 0.24 | -3.74 | 2.74 | 2.00 |
| 2018 | 0.27 | 2.98 | 1.95 | 2.13 | -1.57 | 3.02 | 2.43 |
| 2019 | -0.12 | 1.45 | 0.37 | 0.52 | -2.94 | 0.91 | 0.31 |
| 2020 | 0.07 | 1.76 | 1.11 | 1.61 | -0.67 | 1.77 | 1.38 |
| 2021 | 0.54 | 0.22 | -0.55 | -0.29 | -3.34 | 0.16 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.44

- Top 1% of name-days: 33% of the gross P&L (14% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 1.79% against 1.92%).
- Against the market: long side 0.56% a year (Sharpe 0.91), short side 1.31% (Sharpe 1.30; positive = its names lagged the market); long share 30%. Raw: long 8.44%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.08% | 1.49 | 0.31 |
| mid | 48% | 0.92% | 1.16 | 0.33 |
| high | -4% | -0.08% | -0.08 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APPY@2007-08-28 | RIOT | 0.049% | 2.5% | 439 |
| PATK@2004-01-02 | PATK | -0.045% | -2.3% | 1491 |
| PCYC@2004-01-02 |  | -0.043% | -2.2% | 857 |
| NWS.A@2004-11-12 |  | -0.042% | -2.2% | 1822 |
| SPB@2010-03-18 | SPB | -0.040% | -2.1% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.040% | 2.1% | 1868 |
| ABFS@2004-01-02 | ARCB | -0.039% | -2.1% | 2517 |
| CYTK@2004-04-29 | CYTK | -0.039% | -2.0% | 1155 |
| X@2004-01-02 | X | -0.038% | -2.0% | 2517 |
| DW@2004-01-02 | LCII | -0.037% | -1.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00227 | 92.6% | -0.2104% | -1.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00199 | 86.9% | -0.1728% | -0.9% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00293 | 56.9% | -0.1666% | -0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00209 | 70.5% | -0.1472% | -0.8% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.00325 | 44.9% | -0.1458% | -0.8% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.00341 | 42.4% | -0.1445% | -0.8% |  |
| 2021-01-27 | SRNE@2013-10-25 | SRNE | -0.00304 | 46.2% | -0.1404% | -0.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.00288 | -48.7% | 0.1402% | 0.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00289 | -48.4% | 0.1400% | 0.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00160 | 87.0% | -0.1394% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: -143% of the gross P&L (17% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 0.89% against 0.94%).
- Against the market: long side 0.32% a year (Sharpe 0.49), short side 0.58% (Sharpe 0.45; positive = its names lagged the market); long share 36%. Raw: long 8.20%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.19% | 0.24 | 0.30 |
| mid | 88% | 0.83% | 0.99 | 0.32 |
| high | -9% | -0.08% | -0.11 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KPTI@2013-11-06 | KPTI | 0.051% | 5.4% | 1699 |
| TGI@2004-01-02 | TGI | 0.047% | 5.0% | 2517 |
| DVAX@2004-02-19 | DVAX | 0.044% | 4.7% | 1029 |
| NVAX@2004-01-02 | NVAX | -0.043% | -4.5% | 985 |
| BLUE@2013-06-19 | BLUE | 0.043% | 4.5% | 1868 |
| RRGB@2004-01-02 | RRGB | -0.040% | -4.2% | 2517 |
| ARIA@2004-01-02 |  | -0.040% | -4.2% | 1257 |
| NAV@2004-01-02 |  | -0.039% | -4.2% | 2411 |
| ZONA@2004-01-02 | RPRX | -0.039% | -4.1% | 674 |
| LCC@2005-09-27 | AAL | -0.037% | -3.9% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00186 | 230.9% | -0.4297% | -4.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00174 | 172.2% | -0.2988% | -3.2% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | -0.00294 | 66.3% | -0.1948% | -2.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00228 | -81.2% | 0.1847% | 2.0% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00231 | 74.6% | -0.1725% | -1.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00263 | 64.9% | -0.1709% | -1.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00200 | -85.4% | 0.1709% | 1.8% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00185 | 87.0% | -0.1613% | -1.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00211 | 76.3% | -0.1611% | -1.7% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00315 | -48.9% | 0.1539% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.22 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **24,250**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
