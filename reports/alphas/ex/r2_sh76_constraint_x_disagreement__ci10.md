# r2_sh76_constraint_x_disagreement__ci10

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the CI hinge moved to its top tenth: -max(xr(CI) - 0.4, 0) * max(DIS, 0) (SH77: the effect sits in CI's top decile).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.41 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -392% / 24% / -46% |
| rank IC (1 session ahead), mean | -0.0048 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.09 |
| residual Sharpe after momentum and reversal | 0.28 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.30 |
| rank IC x 100 | -0.48 | 0.01 |
| IC t-stat | -2.35 | 0.10 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.26 |
| Sharpe, gross, best-net half-life | 0.30 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.28** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.17 | 0.09 | 0.03 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | -0.33 | 0.04 | 0.08 | -0.59 | 0.01 | -0.05 | 0.13 | 0.12 | -0.03 | 0.05 | 0.15 | 0.04 | -0.07 | 0.45 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.17 | -1.13% | 1.47% | 11.7% |
| 2 | -0.14 | 0.20 | -0.47% | 0.91% | 7.2% |
| 5 | -0.08 | 0.21 | -0.26% | 0.72% | 5.7% |
| 10 | -0.02 | 0.23 | -0.07% | 0.60% | 4.8% |
| 20 | 0.04 | 0.26 | 0.15% | 0.50% | 4.0% |
| 40 | 0.09 | 0.29 | 0.31% | 0.44% | 3.5% |
| 60 | 0.10 | 0.30 | 0.35% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.48 | -0.46 | -0.49 | -0.48 | -0.49 | -0.51 | -0.50 | -0.46 | -0.43 | -0.42 | -0.45 | -0.45 | -0.48 | -0.51 | -0.54 | -0.54 | -0.55 | -0.56 | -0.56 | -0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | 1.19 | 0.97 | 2.20 | 1.57 | 1.19 | 0.97 |
| 2013 | -0.59 | -0.12 | -0.35 | -0.32 | -0.98 | -0.12 | -0.35 |
| 2014 | -0.64 | 3.16 | 2.92 | 2.64 | 1.96 | 3.16 | 2.92 |
| 2015 | -1.22 | 2.54 | 2.29 | 1.96 | 1.30 | 2.54 | 2.29 |
| 2016 | -0.07 | 0.04 | -0.19 | -0.36 | -1.02 | 0.04 | -0.19 |
| 2017 | -0.60 | -0.46 | -0.70 | -1.11 | -1.71 | -0.46 | -0.70 |
| 2018 | -0.21 | -1.23 | -1.51 | 0.30 | -0.33 | -1.23 | -1.51 |
| 2019 | -0.29 | 0.43 | 0.19 | -0.05 | -0.66 | 0.43 | 0.19 |
| 2020 | 0.10 | -1.85 | -2.04 | -1.63 | -2.02 | -1.85 | -2.04 |
| 2021 | -0.85 | 0.39 | 0.28 | -0.14 | -0.40 | 0.39 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: -392% of the gross P&L (24% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.36% against 1.02%).
- Against the market: long side 0.35% a year (Sharpe 0.16), short side 0.64% (Sharpe 0.15; positive = its names lagged the market); long share 36%. Raw: long 8.22%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 244% | 2.49% | 0.82 | 0.34 |
| mid | 1% | 0.01% | 0.01 | 0.36 |
| high | -145% | -1.49% | -0.73 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.185% | -18.1% | 565 |
| ADPT@2014-06-25 | ADPT | 0.137% | 13.4% | 442 |
| X@2004-01-02 | X | -0.115% | -11.3% | 2517 |
| RH@2012-11-02 | RH | -0.114% | -11.2% | 2055 |
| GME@2004-01-02 | GME | -0.107% | -10.5% | 2285 |
| ESPR@2013-06-26 | ESPR | 0.106% | 10.3% | 1762 |
| AVII@2004-01-02 | SRPT | -0.101% | -9.9% | 2328 |
| WFR@2004-01-02 | SUNE | 0.097% | 9.5% | 671 |
| TSLA@2010-06-29 | TSLA | -0.097% | -9.5% | 2517 |
| TDOC@2015-07-01 | TDOC | -0.095% | -9.3% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00462 | 199.7% | -0.9234% | -9.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00416 | 171.6% | -0.7146% | -7.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00392 | 151.2% | -0.5924% | -5.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00327 | 168.1% | -0.5492% | -5.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00358 | 130.0% | -0.4657% | -4.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00657 | -68.0% | 0.4464% | 4.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00148 | 295.4% | 0.4367% | 4.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00490 | 87.3% | -0.4277% | -4.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00471 | 87.7% | -0.4128% | -4.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00498 | -81.2% | 0.4044% | 4.0% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -824% of the gross P&L (26% of the absolute contributions); top 10 names: -127%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.82% against 0.59%).
- Against the market: long side 0.27% a year (Sharpe 0.11), short side 0.28% (Sharpe 0.07; positive = its names lagged the market); long share 49%. Raw: long 8.13%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 404% | 2.37% | 0.79 | 0.32 |
| mid | -42% | -0.25% | -0.12 | 0.38 |
| high | -262% | -1.53% | -0.71 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.187% | -31.8% | 565 |
| CWEI@2004-01-02 |  | -0.124% | -21.2% | 1340 |
| AVII@2004-01-02 | SRPT | -0.117% | -19.9% | 2328 |
| CWH@2016-10-07 | CWH | -0.107% | -18.2% | 1070 |
| NVAX@2004-01-02 | NVAX | -0.102% | -17.3% | 985 |
| GME@2004-01-02 | GME | -0.101% | -17.3% | 2245 |
| W@2014-10-02 | W | -0.099% | -16.9% | 1574 |
| LCI@2004-01-02 | LCI | 0.096% | 16.4% | 1639 |
| IPOA@2017-09-29 | SPCE | -0.089% | -15.2% | 545 |
| ESPR@2013-06-26 | ESPR | 0.087% | 14.9% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00379 | 199.7% | -0.7573% | -12.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00406 | 171.6% | -0.6974% | -11.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00427 | 151.2% | -0.6460% | -11.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00479 | 130.0% | -0.6231% | -10.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00271 | 168.1% | -0.4557% | -7.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00440 | -92.8% | 0.4085% | 7.0% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00454 | 87.3% | -0.3966% | -6.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00133 | 295.4% | 0.3928% | 6.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00451 | 87.0% | -0.3920% | -6.7% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00467 | 82.2% | -0.3840% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.23 | -0.47 |

## Trials

Trials in this window, every evaluation counted: **79,725**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
