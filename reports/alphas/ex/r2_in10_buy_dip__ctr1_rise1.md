# r2_in10_buy_dip__ctr1_rise1

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); mirror: signed size ln((1 + bps) / 2) on the events after a rise, Z >= 1, L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.41 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 32% / 40% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0057 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.49% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 17% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.24 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.24 |
| residual Sharpe after momentum and reversal | 0.41 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.21 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.12 | 0.18 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.71 |
| Sharpe, gross, best-net half-life | 0.40 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.41** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.29 | 0.28 | 0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.09 | -0.06 | 0.02 | -0.02 | 0.00 | -0.01 | 0.02 | 0.01 | -0.04 | -0.02 | -0.10 | -0.07 | 0.07 | 0.03 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.29 | -0.34% | 0.68% | 5.4% |
| 2 | -0.15 | 0.23 | -0.22% | 0.50% | 4.0% |
| 5 | -0.28 | 0.04 | -0.46% | 0.45% | 3.5% |
| 10 | -0.17 | 0.13 | -0.31% | 0.45% | 3.6% |
| 20 | -0.38 | -0.11 | -0.87% | 0.46% | 3.6% |
| 40 | -0.34 | -0.08 | -0.71% | 0.35% | 2.8% |
| 60 | 0.14 | 0.40 | 0.29% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.22 | -0.01 | 0.10 | 0.60 | 0.59 | 0.65 | 0.51 | 0.66 | 0.62 | 0.09 | -0.17 | -0.27 | -0.24 | -0.38 | 0.25 | -0.19 | -0.10 | -0.12 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.38 | 0.04 | -1.20 | -1.59 | 0.38 | 0.04 |
| 2013 | -1.73 | -0.83 | -1.10 | -0.49 | -1.16 | -0.83 | -1.10 |
| 2014 | -0.30 | -0.95 | -1.13 | -0.48 | -0.99 | -0.95 | -1.13 |
| 2015 | 0.97 | -0.38 | -0.60 | 0.87 | 0.19 | -0.38 | -0.60 |
| 2016 | -0.71 | 0.87 | 0.61 | 1.18 | 0.46 | 0.87 | 0.61 |
| 2017 | -0.66 | 0.81 | 0.49 | 2.09 | 1.55 | 0.81 | 0.49 |
| 2018 | -2.04 | -1.33 | -1.65 | -0.16 | -0.78 | -1.33 | -1.65 |
| 2019 | 1.44 | 0.95 | 0.68 | -0.46 | -1.19 | 0.95 | 0.68 |
| 2020 | 1.08 | 1.99 | 1.68 | 0.00 | -0.48 | 1.99 | 1.68 |
| 2021 | 1.78 | 1.38 | 1.16 | 0.01 | -0.28 | 1.38 | 1.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 26% of the gross P&L (32% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.78% against 0.83%).
- Against the market: long side 0.36% a year (Sharpe 0.20), short side 0.49% (Sharpe 0.28; positive = its names lagged the market); long share 42%. Raw: long 6.75%, short -5.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.67% | 0.45 | 0.26 |
| mid | 5% | 0.04% | 0.03 | 0.27 |
| high | 14% | 0.12% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXEL@2004-01-02 | EXEL | 0.193% | 23.3% | 1520 |
| AREX@2007-11-08 | AREX | -0.138% | -16.7% | 641 |
| ABMD@2004-01-02 | ABMD | 0.136% | 16.5% | 2082 |
| GIMO@2013-06-12 |  | 0.134% | 16.2% | 784 |
| STMP@2004-01-02 | STMP | 0.130% | 15.7% | 2151 |
| ACV@2004-01-02 | SBH | -0.127% | -15.4% | 2175 |
| PRTY@2015-04-16 | PRTY | 0.110% | 13.2% | 740 |
| BXC@2004-12-14 | BXC | -0.106% | -12.8% | 314 |
| BHVN@2017-05-04 | BHVN | 0.097% | 11.8% | 832 |
| X@2004-01-02 | X | -0.095% | -11.5% | 2175 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01513 | 32.0% | 0.4834% | 5.8% |  |
| 2013-10-30 | NUVA@2004-05-13 | NUVA | -0.02134 | 22.3% | -0.4765% | -5.8% |  |
| 2014-12-17 | AREX@2007-11-08 | AREX | 0.02047 | 21.6% | 0.4418% | 5.3% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00648 | -67.2% | 0.4353% | 5.3% |  |
| 2021-04-13 | DFBH@2018-05-24 | AHCO | 0.02155 | -19.7% | -0.4252% | -5.1% |  |
| 2015-01-12 | REXX@2007-07-25 | REXX | 0.02023 | -20.1% | -0.4068% | -4.9% |  |
| 2021-01-20 | BZH@2004-01-02 | BZH | 0.02441 | 16.6% | 0.4064% | 4.9% |  |
| 2018-10-30 | UAA@2016-12-07 | UAA | -0.01449 | 27.7% | -0.4014% | -4.9% |  |
| 2021-02-09 | COTY@2013-06-13 | COTY | -0.02613 | -15.1% | 0.3949% | 4.8% |  |
| 2015-08-07 | STMP@2004-01-02 | STMP | 0.01419 | 27.7% | 0.3936% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -97% of the gross P&L (49% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.37% against 0.39%).
- Against the market: long side -0.08% a year (Sharpe -0.07), short side 0.47% (Sharpe 0.41; positive = its names lagged the market); long share -21%. Raw: long 0.94%, short -0.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 114% | 0.44% | 0.46 | 0.05 |
| mid | -50% | -0.19% | -0.19 | 0.06 |
| high | 36% | 0.14% | 0.16 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AREX@2007-11-08 | AREX | -0.145% | -37.5% | 81 |
| RVNC@2014-02-06 | RVNC | 0.108% | 27.8% | 310 |
| OPK@2007-06-13 | OPK | -0.098% | -25.4% | 203 |
| W@2014-10-02 | W | 0.091% | 23.6% | 314 |
| REXX@2007-07-25 | REXX | -0.091% | -23.5% | 70 |
| VRX@2004-01-02 | BHC | 0.080% | 20.6% | 426 |
| INSY@2013-05-02 | INSY | 0.078% | 20.2% | 240 |
| CFR@2004-01-02 | CFR | 0.074% | 19.3% | 426 |
| PTCT@2013-06-20 | PTCT | 0.072% | 18.6% | 378 |
| COUP@2014-03-07 | QUOT | -0.072% | -18.6% | 356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-05 | RVNC@2014-02-06 | RVNC | 0.02955 | 33.7% | 0.9944% | 25.8% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01228 | -48.2% | -0.5922% | -15.3% |  |
| 2018-12-11 | CORT@2004-04-14 | CORT | 0.01764 | 32.3% | 0.5695% | 14.7% |  |
| 2014-11-28 | REXX@2007-07-25 | REXX | 0.02466 | -17.9% | -0.4413% | -11.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00755 | 55.7% | 0.4204% | 10.9% |  |
| 2014-12-22 | REXX@2007-07-25 | REXX | 0.02741 | -14.5% | -0.3982% | -10.3% |  |
| 2014-12-08 | REXX@2007-07-25 | REXX | 0.02173 | -18.2% | -0.3957% | -10.2% |  |
| 2014-12-17 | REXX@2007-07-25 | REXX | 0.02798 | 13.9% | 0.3882% | 10.1% |  |
| 2016-02-11 | BID@2004-01-02 | BID | -0.02131 | -17.5% | 0.3731% | 9.7% |  |
| 2014-11-28 | AREX@2007-11-08 | AREX | 0.02452 | -14.8% | -0.3631% | -9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.01 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **41,330**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
