# r2_sh79_flow_in_constrained_names__in_l_cihi

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside the more liquid half's top third of CI (ranked within the half; gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 22% / -73% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.15 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | -0.01 |
| residual Sharpe after momentum and reversal | 0.16 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.31 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.46 | -0.16 |
| P&L t-stat, gross, unsmoothed | -0.13 | -0.03 |
| Sharpe, gross, best-net half-life | 0.16 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.16 | **0.16** | -0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | -0.04 | -0.03 | -0.03 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | -0.12 | -0.01 | 0.06 | -0.08 | -0.08 | -0.03 | -0.15 | 0.12 | 0.04 | 0.06 | 0.03 | 0.04 | -0.09 | 0.06 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | -0.04 | -3.68% | 3.32% | 26.4% |
| 2 | -0.98 | -0.13 | -2.68% | 2.07% | 16.4% |
| 5 | -0.80 | -0.12 | -2.13% | 1.57% | 12.5% |
| 10 | -0.64 | -0.07 | -1.68% | 1.23% | 9.8% |
| 20 | -0.49 | -0.02 | -1.26% | 0.96% | 7.6% |
| 40 | -0.34 | 0.07 | -0.84% | 0.76% | 6.0% |
| 60 | -0.22 | 0.16 | -0.54% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.01 | -0.03 | -0.01 | 0.01 | -0.00 | 0.01 | 0.01 | 0.01 | -0.00 | -0.01 | -0.05 | -0.04 | -0.00 | 0.02 | 0.01 | -0.01 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.02 | -0.46 | -0.23 | -1.84 | -0.02 | -0.46 |
| 2013 | 0.26 | 1.17 | 0.64 | 1.81 | 0.11 | 1.17 | 0.64 |
| 2014 | 0.27 | 1.04 | 0.64 | 1.18 | -0.46 | 1.04 | 0.64 |
| 2015 | 0.10 | -0.62 | -1.10 | 0.75 | -0.93 | -0.62 | -1.10 |
| 2016 | -0.11 | 1.10 | 0.67 | -0.96 | -2.35 | 1.10 | 0.67 |
| 2017 | -0.05 | 1.03 | 0.56 | 0.63 | -0.80 | 1.03 | 0.56 |
| 2018 | -0.30 | 0.37 | -0.06 | 0.10 | -1.13 | 0.37 | -0.06 |
| 2019 | -0.28 | -0.05 | -0.48 | -1.26 | -2.48 | -0.05 | -0.48 |
| 2020 | -0.09 | -2.26 | -2.56 | -0.63 | -1.51 | -2.26 | -2.56 |
| 2021 | 0.05 | 0.95 | 0.70 | -0.69 | -1.69 | 0.95 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.16

- Top 1% of name-days: -41% of the gross P&L (22% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.57% against 0.39%).
- Against the market: long side 0.67% a year (Sharpe 0.22), short side -0.24% (Sharpe -0.07; positive = its names lagged the market); long share 157%. Raw: long 8.49%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.10% | -0.35 | 0.02 |
| mid | 85% | 0.33% | 0.18 | 0.42 |
| high | 40% | 0.15% | 0.08 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.155% | -40.1% | 2517 |
| SQ@2015-11-19 | SQ | -0.143% | -36.9% | 1278 |
| BLNK@2018-02-14 | BLNK | -0.141% | -36.6% | 335 |
| GPRO@2014-06-26 | GPRO | 0.123% | 32.0% | 1242 |
| X@2004-01-02 | X | 0.119% | 30.7% | 2517 |
| CPE@2004-01-02 | CPE | 0.114% | 29.5% | 1056 |
| DPHC@2019-04-17 | RIDE | -0.108% | -27.9% | 127 |
| SRNE@2013-10-25 | SRNE | 0.094% | 24.3% | 378 |
| CLR@2007-05-15 | CLR | -0.092% | -23.9% | 2517 |
| SAVE@2011-05-26 | SAVE | -0.092% | -23.8% | 1927 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00310 | 295.4% | -0.9171% | -23.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00895 | 87.3% | 0.7809% | 20.3% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.01662 | 42.9% | 0.7134% | 18.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00643 | 74.3% | -0.4775% | -12.4% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | 0.01031 | 43.7% | 0.4502% | 11.7% |  |
| 2020-03-16 | KOD@2018-10-04 | KOD | -0.01721 | -24.2% | 0.4159% | 10.8% |  |
| 2021-02-08 | APPY@2007-08-28 | RIOT | -0.01003 | 40.2% | -0.4035% | -10.5% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00793 | 47.2% | -0.3738% | -9.7% |  |
| 2020-11-09 | ARCT@2017-11-16 | ARCT | -0.00796 | -45.4% | 0.3611% | 9.4% |  |
| 2019-05-31 | ZUO@2018-04-12 | ZUO | -0.01213 | -29.7% | 0.3604% | 9.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 597% of the gross P&L (11% of the absolute contributions); top 10 names: -76%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.15% against -0.11%).
- Against the market: long side 0.71% a year (Sharpe 0.22), short side -0.80% (Sharpe -0.21; positive = its names lagged the market); long share -781%. Raw: long 8.56%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | -0.00% | -0.67 | 0.00 |
| mid | -103% | 0.11% | 0.06 | 0.41 |
| high | 200% | -0.22% | -0.10 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.154% | -138.5% | 1720 |
| GME@2004-01-02 | GME | 0.133% | -119.6% | 2227 |
| FOSL@2004-01-02 | FOSL | 0.129% | -116.1% | 1275 |
| AVII@2004-01-02 | SRPT | -0.113% | 102.2% | 2226 |
| TER@2004-01-02 | TER | -0.113% | 102.2% | 1185 |
| MARA@2014-07-28 | MARA | 0.113% | -101.9% | 242 |
| IPOA@2017-09-29 | SPCE | -0.111% | 99.9% | 518 |
| PLUG@2004-01-02 | PLUG | -0.108% | 97.3% | 439 |
| NVAX@2004-01-02 | NVAX | 0.104% | -94.0% | 843 |
| OXY@2004-01-02 | OXY | -0.102% | 92.1% | 434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00665 | 87.0% | 0.5784% | -52.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00644 | 81.6% | -0.5252% | 47.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00521 | 98.0% | -0.5106% | 46.1% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00682 | 65.5% | -0.4469% | 40.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00516 | -86.4% | 0.4457% | -40.2% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00461 | -92.8% | 0.4278% | -38.6% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00593 | 70.5% | -0.4187% | 37.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00370 | 99.8% | -0.3691% | 33.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00469 | 76.6% | 0.3591% | -32.4% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | -0.00790 | -43.1% | 0.3401% | -30.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -3.88 | 0.05 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **82,091**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
