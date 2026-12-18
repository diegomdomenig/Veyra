# r2_ow1_skill_trade_follow__tb_h42_liq

13F trades of active filers (10-500 positions) weighted by point-in-time trade skill (SKT: buys minus sells, sector-relative return over the quarter after disclosure); skilled minus unskilled, live 42 sessions, only names in the top two thirds of 63-session dollar volume (as of t-1, held 21 sessions).

Family OW, catalogue idea OW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.18** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.23 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.18 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 20% / 11% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0019 / 3.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 1.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.96 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.80 | 0.59 |
| residual Sharpe after momentum and reversal | 1.23 | 0.98 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.94 |
| rank IC x 100 | 0.14 | 0.07 |
| IC t-stat | 2.58 | 1.23 |
| P&L t-stat, gross, unsmoothed | 2.40 | 1.79 |
| Sharpe, gross, best-net half-life | 1.18 | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.42 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.18 | **1.23** | -0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.80 | 0.85 | -0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.06 | 0.03 | -0.00 | -0.03 | -0.05 | 0.04 | -0.07 | -0.02 | -0.00 | 0.02 | 0.04 | 0.01 | -0.08 | 0.02 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.80 | -0.90% | 2.12% | 16.8% |
| 2 | 0.11 | 0.98 | 0.20% | 1.29% | 10.3% |
| 5 | 0.47 | 1.17 | 0.83% | 0.96% | 7.7% |
| 10 | 0.60 | 1.18 | 1.02% | 0.74% | 5.9% |
| 20 | 0.55 | 1.04 | 0.93% | 0.58% | 4.6% |
| 40 | 0.48 | 0.91 | 0.81% | 0.47% | 3.8% |
| 60 | 0.46 | 0.86 | 0.79% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.12 | 0.16 | 0.19 | 0.21 | 0.21 | 0.22 | 0.23 | 0.24 | 0.21 | 0.19 | 0.15 | 0.16 | 0.16 | 0.15 | 0.18 | 0.19 | 0.17 | 0.21 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.51 | -1.19 | -0.94 | -2.37 | -0.51 | -1.19 |
| 2013 | 0.35 | 1.71 | 1.06 | 2.00 | 0.39 | 1.71 | 1.06 |
| 2014 | 0.46 | 2.81 | 2.17 | 1.53 | 0.10 | 2.81 | 2.17 |
| 2015 | 0.16 | 1.58 | 0.97 | -0.01 | -1.29 | 1.58 | 0.97 |
| 2016 | 0.46 | 0.93 | 0.33 | 1.04 | -0.18 | 0.93 | 0.33 |
| 2017 | 0.03 | -0.88 | -1.54 | -0.59 | -1.96 | -0.88 | -1.54 |
| 2018 | 0.05 | 0.57 | -0.07 | 1.27 | -0.06 | 0.57 | -0.07 |
| 2019 | 0.04 | 0.52 | -0.03 | 0.80 | -0.46 | 0.52 | -0.03 |
| 2020 | -0.02 | 2.14 | 1.65 | 1.43 | 0.33 | 2.14 | 1.65 |
| 2021 | 0.15 | 2.14 | 1.68 | 1.29 | 0.17 | 2.14 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.18

- Top 1% of name-days: 69% of the gross P&L (20% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.90% against 2.01%).
- Against the market: long side 0.86% a year (Sharpe 0.45), short side 1.13% (Sharpe 0.58; positive = its names lagged the market); long share 43%. Raw: long 8.71%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.31% | 0.53 | 0.06 |
| mid | 47% | 0.95% | 0.69 | 0.53 |
| high | 37% | 0.75% | 0.71 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | 0.097% | 4.8% | 2306 |
| CRC@2014-12-01 | CRC | 0.097% | 4.8% | 942 |
| NVAX@2004-01-02 | NVAX | 0.089% | 4.4% | 981 |
| CSIQ@2006-11-09 | CSIQ | -0.086% | -4.3% | 2141 |
| PTLA@2013-05-22 |  | 0.068% | 3.4% | 1354 |
| GME@2004-01-02 | GME | 0.064% | 3.2% | 2283 |
| SONO@2018-08-02 | SONO | 0.063% | 3.1% | 584 |
| IRTC@2016-10-20 | IRTC | -0.058% | -2.9% | 886 |
| PLAY@2014-10-10 | PLAY | -0.056% | -2.8% | 1573 |
| AIMT@2015-08-06 |  | -0.055% | -2.7% | 734 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00440 | 130.0% | 0.5716% | 2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00332 | 114.4% | 0.3795% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00212 | 171.6% | -0.3638% | -1.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00329 | 103.9% | 0.3415% | 1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00326 | 103.9% | 0.3393% | 1.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00385 | 85.8% | -0.3308% | -1.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00540 | 59.9% | -0.3233% | -1.6% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00400 | 72.7% | 0.2910% | 1.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00427 | 64.4% | 0.2750% | 1.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.00345 | 74.3% | 0.2567% | 1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 59% of the gross P&L (20% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.38% against 1.47%).
- Against the market: long side 0.79% a year (Sharpe 0.40), short side 0.68% (Sharpe 0.33; positive = its names lagged the market); long share 54%. Raw: long 8.61%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.07% | 0.12 | 0.04 |
| mid | 61% | 0.89% | 0.61 | 0.54 |
| high | 35% | 0.51% | 0.44 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.107% | 7.3% | 926 |
| CSIQ@2006-11-09 | CSIQ | -0.100% | -6.8% | 1785 |
| SM@2004-01-02 | SM | 0.084% | 5.7% | 2306 |
| SFIX@2017-11-17 | SFIX | 0.069% | 4.7% | 795 |
| AVII@2004-01-02 | SRPT | -0.067% | -4.5% | 2290 |
| CD@2004-01-02 | CAR | 0.063% | 4.3% | 2517 |
| ADNT@2016-10-31 | ADNT | 0.063% | 4.2% | 1047 |
| HGSI@2004-01-02 |  | -0.061% | -4.2% | 170 |
| PTLA@2013-05-22 |  | 0.060% | 4.1% | 1354 |
| VUZI@2015-01-28 | VUZI | 0.058% | 4.0% | 212 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00633 | 97.6% | -0.6175% | -4.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00456 | 130.0% | 0.5929% | 4.0% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00622 | 59.8% | 0.3720% | 2.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00347 | 103.9% | 0.3605% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00179 | 199.7% | -0.3575% | -2.4% |  |
| 2012-07-23 | NXY@2004-01-02 | NXY | 0.00627 | 51.8% | 0.3246% | 2.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00351 | -85.4% | 0.2999% | 2.0% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00343 | 85.8% | -0.2944% | -2.0% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00395 | 72.7% | 0.2870% | 2.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00418 | 64.4% | 0.2688% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.24 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **18,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
