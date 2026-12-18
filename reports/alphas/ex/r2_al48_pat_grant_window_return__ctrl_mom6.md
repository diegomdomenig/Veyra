# r2_al48_pat_grant_window_return__ctrl_mom6

AL48 control: 6-month momentum, 12-1 style (log return over rows t-126 .. t-22), on E_pat.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 15% / 53% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.69 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.37% / -1.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.06 |
| residual Sharpe after momentum and reversal | 0.15 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.23 |
| rank IC x 100 | 0.74 | 0.80 |
| IC t-stat | 3.69 | 3.26 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.21 |
| Sharpe, gross, best-net half-life | 0.41 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.77 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.15** | 0.99 | 0.01 | 0.80 |
| unsmoothed (h0) | 0.22 | -0.10 | 0.78 | -0.04 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.16 | 0.03 | -0.05 | 0.01 | 0.85 | -0.02 | 0.35 | 0.19 | -0.31 | -0.31 | -0.25 | -0.25 | 0.26 | 0.77 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.22 | -0.93% | 1.65% | 13.1% |
| 2 | 0.05 | 0.29 | 0.21% | 0.80% | 6.3% |
| 5 | 0.14 | 0.33 | 0.61% | 0.59% | 4.7% |
| 10 | 0.19 | 0.36 | 0.86% | 0.50% | 3.9% |
| 20 | 0.24 | 0.39 | 1.09% | 0.44% | 3.5% |
| 40 | 0.26 | 0.40 | 1.28% | 0.40% | 3.2% |
| 60 | 0.28 | 0.41 | 1.41% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.74 | 0.76 | 0.76 | 0.76 | 0.76 | 0.75 | 0.78 | 0.76 | 0.77 | 0.77 | 0.74 | 0.71 | 0.71 | 0.72 | 0.74 | 0.75 | 0.74 | 0.73 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.61 | 0.47 | -0.46 | -1.02 | 0.61 | 0.47 |
| 2013 | 0.40 | 1.60 | 1.41 | 0.96 | 0.28 | 1.60 | 1.41 |
| 2014 | 0.25 | -0.46 | -0.65 | -0.37 | -1.00 | -0.46 | -0.65 |
| 2015 | 1.62 | 0.87 | 0.74 | 0.84 | 0.42 | 0.87 | 0.74 |
| 2016 | 0.43 | -1.33 | -1.49 | -0.55 | -1.16 | -1.33 | -1.49 |
| 2017 | 1.38 | 1.35 | 1.21 | 1.01 | 0.52 | 1.35 | 1.21 |
| 2018 | 1.31 | 0.61 | 0.47 | 1.26 | 0.82 | 0.61 | 0.47 |
| 2019 | 0.26 | -0.37 | -0.49 | -0.78 | -1.23 | -0.37 | -0.49 |
| 2020 | 0.91 | 0.45 | 0.37 | 0.32 | 0.04 | 0.45 | 0.37 |
| 2021 | 0.94 | 0.90 | 0.78 | 0.06 | -0.35 | 0.90 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -48% of the gross P&L (15% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.72% against 2.05%).
- Against the market: long side 3.37% a year (Sharpe 0.74), short side -1.29% (Sharpe -0.45; positive = its names lagged the market); long share 162%. Raw: long 11.21%, short -9.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | -0.68% | -0.39 | 0.27 |
| mid | 91% | 1.86% | 0.73 | 0.32 |
| high | 42% | 0.87% | 0.35 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.156% | 7.6% | 926 |
| INHX@2004-06-04 |  | 0.153% | 7.5% | 40 |
| AXSM@2015-11-19 | AXSM | 0.144% | 7.0% | 695 |
| ENPH@2012-03-30 | ENPH | 0.140% | 6.9% | 989 |
| AVII@2004-01-02 | SRPT | 0.137% | 6.7% | 2328 |
| PCYC@2004-01-02 |  | 0.133% | 6.5% | 857 |
| GPAC@2015-10-29 | PRPL | 0.118% | 5.8% | 442 |
| ARWR@2004-09-03 | ARWR | 0.113% | 5.5% | 1389 |
| MGNX@2013-10-10 | MGNX | -0.111% | -5.5% | 1742 |
| ARIA@2004-01-02 |  | 0.109% | 5.3% | 1227 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01039 | 140.1% | 1.4554% | 7.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00559 | 199.7% | 1.1163% | 5.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00503 | 145.0% | 0.7290% | 3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00315 | 230.9% | -0.7278% | -3.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00570 | 103.9% | 0.5918% | 2.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00794 | 68.6% | 0.5449% | 2.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00551 | 98.0% | 0.5399% | 2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00272 | 193.5% | -0.5256% | -2.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00489 | 101.1% | 0.4948% | 2.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00435 | 97.6% | -0.4244% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -104% of the gross P&L (13% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.96% against 0.97%).
- Against the market: long side 2.19% a year (Sharpe 0.53), short side -1.17% (Sharpe -0.42; positive = its names lagged the market); long share 214%. Raw: long 10.02%, short -9.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -64% | -0.62% | -0.40 | 0.27 |
| mid | 98% | 0.95% | 0.46 | 0.32 |
| high | 65% | 0.63% | 0.28 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INHX@2004-06-04 |  | 0.105% | 10.8% | 40 |
| IMMU@2004-01-02 |  | 0.104% | 10.7% | 926 |
| PCYC@2004-01-02 |  | 0.098% | 10.1% | 857 |
| PBYI@2012-10-19 | PBYI | -0.098% | -10.1% | 1924 |
| STMP@2004-01-02 |  | 0.096% | 9.9% | 2475 |
| ITCI@2014-01-31 | ITCI | -0.093% | -9.5% | 1595 |
| GPAC@2015-10-29 | PRPL | 0.086% | 8.9% | 442 |
| SEDG@2015-03-26 | SEDG | 0.084% | 8.6% | 1449 |
| AVAN@2008-04-07 | CLDX | 0.083% | 8.5% | 841 |
| NVDA@2004-01-02 | NVDA | 0.080% | 8.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00716 | 140.1% | 1.0034% | 10.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00440 | 199.7% | 0.8779% | 9.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00211 | 295.4% | -0.6233% | -6.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00439 | 130.0% | -0.5711% | -5.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00337 | 145.0% | 0.4886% | 5.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00265 | 171.6% | -0.4543% | -4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00222 | 193.5% | -0.4292% | -4.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00382 | 103.9% | 0.3967% | 4.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00452 | 68.6% | 0.3098% | 3.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00343 | 89.7% | -0.3079% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.59 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **41,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
