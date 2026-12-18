# r2_xs21_ea_insider_contra_response__ctr_h10

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); contra buys (R < 0) x = ln((1 + bps) / 2) (1 + |EAR2| / sigma63 / 3) (IN1's signed size); DEC(x, 10) (short hold).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.85 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.70 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 71% / 39% / 38% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0064 / -1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 7.5% |
| cost-model cost a year | 4.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / 0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 36% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.75 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.26 | 0.21 |
| residual Sharpe after momentum and reversal | 0.85 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.66 |
| rank IC x 100 | 0.16 | -0.27 |
| IC t-stat | 0.57 | -1.10 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.63 |
| Sharpe, gross, best-net half-life | 0.76 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.27 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.76 | **0.85** | 0.06 | -0.09 | 0.04 |
| unsmoothed (h0) | 0.26 | 0.31 | 0.04 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.07 | -0.00 | -0.02 | -0.08 | 0.13 | 0.14 | 0.08 | -0.01 | -0.10 | -0.09 | -0.11 | -0.09 | 0.10 | 0.06 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.26 | -1.24% | 1.62% | 12.8% |
| 2 | -0.45 | 0.27 | -0.79% | 1.17% | 9.3% |
| 5 | -0.23 | 0.38 | -0.43% | 1.01% | 8.0% |
| 10 | 0.21 | 0.76 | 0.42% | 0.95% | 7.5% |
| 20 | 0.13 | 0.57 | 0.29% | 0.81% | 6.4% |
| 40 | 0.12 | 0.46 | 0.22% | 0.39% | 3.1% |
| 60 | 0.14 | 0.46 | 0.25% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.04 | 0.03 | 0.24 | 0.02 | 0.18 | 0.07 | 0.11 | -0.07 | 0.16 | 0.20 | 0.30 | 0.51 | 0.44 | 0.59 | 0.53 | 0.51 | 0.41 | 0.44 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.55 | -1.18 | -1.17 | -2.11 | -0.55 | -1.18 |
| 2013 | -0.23 | 1.00 | 0.37 | 1.19 | 0.18 | 1.00 | 0.37 |
| 2014 | -0.48 | 1.08 | 0.40 | -1.38 | -2.52 | 1.08 | 0.40 |
| 2015 | 1.03 | 1.32 | 0.73 | 0.22 | -0.99 | 1.32 | 0.73 |
| 2016 | -2.02 | -0.15 | -0.78 | 0.78 | -0.17 | -0.15 | -0.78 |
| 2017 | 0.37 | 0.27 | -0.35 | -1.00 | -1.89 | 0.27 | -0.35 |
| 2018 | -0.99 | 0.79 | 0.09 | 0.49 | -0.65 | 0.79 | 0.09 |
| 2019 | 1.68 | 1.20 | 0.52 | 2.03 | 0.90 | 1.20 | 0.52 |
| 2020 | 0.77 | 1.25 | 0.91 | 0.94 | 0.28 | 1.25 | 0.91 |
| 2021 | 1.66 | 0.74 | 0.27 | -0.23 | -1.06 | 0.74 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.76

- Top 1% of name-days: 71% of the gross P&L (39% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.37% against 1.54%).
- Against the market: long side 1.11% a year (Sharpe 0.53), short side 0.44% (Sharpe 0.18; positive = its names lagged the market); long share 72%. Raw: long 7.04%, short -5.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.17% | 0.66 | 0.22 |
| mid | 1% | 0.02% | 0.01 | 0.21 |
| high | 23% | 0.35% | 0.29 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.218% | 14.1% | 357 |
| CRR@2004-01-02 | CRR | 0.159% | 10.3% | 1145 |
| VVI@2004-01-02 | VVI | 0.115% | 7.5% | 1699 |
| AMHC@2004-01-02 | TVTY | 0.100% | 6.5% | 1699 |
| CWH@2016-10-07 | CWH | 0.089% | 5.8% | 730 |
| MTDR@2012-02-02 | MTDR | -0.086% | -5.6% | 1383 |
| DBD@2004-01-02 | DBD | -0.081% | -5.3% | 1287 |
| BGC@2004-01-02 |  | 0.073% | 4.7% | 1099 |
| ORI@2004-01-02 | ORI | -0.073% | -4.7% | 1699 |
| OPK@2007-06-13 | OPK | 0.072% | 4.7% | 941 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01390 | 95.1% | 1.3212% | 8.6% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | -0.01122 | -58.3% | 0.6540% | 4.2% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.02263 | 28.4% | -0.6425% | -4.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00752 | -61.3% | 0.4610% | 3.0% |  |
| 2020-11-09 | BOH@2004-01-02 | BOH | -0.02193 | 20.6% | -0.4511% | -2.9% |  |
| 2020-03-17 | DBD@2004-01-02 | DBD | 0.00870 | 49.4% | 0.4296% | 2.8% |  |
| 2020-11-09 | RL@2004-01-02 | RL | -0.02138 | 19.8% | -0.4234% | -2.8% |  |
| 2015-08-11 | WRLD@2004-01-02 | WRLD | 0.01157 | -34.4% | -0.3977% | -2.6% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00774 | -51.4% | -0.3976% | -2.6% |  |
| 2020-12-15 | ARVN@2018-09-27 | ARVN | 0.01390 | 27.2% | 0.3778% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -9% of the gross P&L (48% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.43% against 0.47%).
- Against the market: long side 0.31% a year (Sharpe 0.16), short side 0.16% (Sharpe 0.07; positive = its names lagged the market); long share 66%. Raw: long 2.39%, short -1.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.09% | 0.06 | 0.12 |
| mid | -25% | -0.12% | -0.07 | 0.11 |
| high | 107% | 0.50% | 0.45 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRR@2004-01-02 | CRR | 0.105% | 22.4% | 618 |
| EXXI@2007-08-01 | EXXI | -0.104% | -22.2% | 250 |
| NBL@2004-01-02 | NBL | 0.098% | 21.0% | 811 |
| DBD@2004-01-02 | DBD | -0.097% | -20.8% | 719 |
| AVII@2004-01-02 | SRPT | 0.093% | 19.9% | 867 |
| CLR@2007-05-15 | CLR | -0.092% | -19.5% | 909 |
| ZONA@2004-01-02 | RPRX | -0.085% | -18.2% | 258 |
| ACV@2004-01-02 | SBH | -0.082% | -17.4% | 909 |
| EVER@2018-06-28 | EVER | 0.080% | 17.0% | 178 |
| OVAS@2013-04-30 | OVAS | 0.078% | 16.6% | 201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | EXXI@2007-08-01 | EXXI | 0.01706 | -36.7% | -0.6253% | -13.4% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | -0.02188 | 28.4% | -0.6212% | -13.3% |  |
| 2017-05-25 | AERI@2013-10-25 | AERI | -0.01557 | 34.0% | -0.5286% | -11.3% |  |
| 2016-03-21 | OVAS@2013-04-30 | OVAS | 0.02383 | 21.1% | 0.5017% | 10.7% |  |
| 2016-03-21 | AVII@2004-01-02 | SRPT | 0.02386 | 20.6% | 0.4918% | 10.5% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00698 | 66.2% | 0.4619% | 9.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00701 | -64.1% | 0.4494% | 9.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00849 | -52.5% | -0.4462% | -9.5% |  |
| 2020-11-09 | BOH@2004-01-02 | BOH | -0.02104 | 20.6% | -0.4328% | -9.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00699 | -61.3% | 0.4280% | 9.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.07 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **43,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
