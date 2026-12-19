# r2_nw71_busy_day_distraction__tot_inv

Post-hoc contrast for __tot: the inverted weight z[k] (1 - B_tot[k]).

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.03 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -226% / 22% / 73% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.31 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.05 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | -0.05 |
| residual Sharpe after momentum and reversal | -0.03 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | -0.03 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.63 | 1.29 |
| P&L t-stat, gross, unsmoothed | -0.05 | -0.16 |
| Sharpe, gross, best-net half-life | 0.09 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **-0.03** | 0.18 | -0.03 | 0.17 |
| unsmoothed (h0) | -0.02 | 0.20 | 0.05 | -0.38 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.19 | -0.01 | 0.08 | -0.03 | -0.05 | 0.37 | 0.04 | 0.15 | 0.14 | -0.17 | -0.14 | -0.09 | -0.08 | 0.11 | 0.18 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | -0.02 | -6.29% | 5.96% | 47.3% |
| 2 | -0.89 | -0.00 | -3.59% | 3.34% | 26.5% |
| 5 | -0.83 | -0.08 | -2.67% | 2.18% | 17.3% |
| 10 | -0.75 | -0.11 | -1.99% | 1.45% | 11.5% |
| 20 | -0.57 | -0.04 | -1.29% | 0.95% | 7.5% |
| 40 | -0.36 | 0.07 | -0.76% | 0.66% | 5.3% |
| 60 | -0.31 | 0.09 | -0.64% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.02 | -0.00 | 0.00 | 0.03 | 0.02 | -0.00 | -0.02 | 0.00 | 0.00 | 0.02 | 0.00 | -0.03 | -0.02 | 0.02 | 0.05 | 0.03 | 0.09 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.97 | 0.48 | -0.15 | -1.52 | 0.97 | 0.48 |
| 2013 | -0.05 | 0.31 | -0.18 | 0.24 | -1.41 | 0.31 | -0.18 |
| 2014 | -0.11 | -0.42 | -0.85 | -0.96 | -2.75 | -0.42 | -0.85 |
| 2015 | 0.26 | 0.24 | -0.23 | -0.56 | -2.08 | 0.24 | -0.23 |
| 2016 | -0.05 | -1.77 | -2.23 | -1.31 | -2.53 | -1.77 | -2.23 |
| 2017 | -0.07 | 1.71 | 1.31 | 0.72 | -0.50 | 1.71 | 1.31 |
| 2018 | 0.10 | 1.04 | 0.63 | -0.66 | -1.89 | 1.04 | 0.63 |
| 2019 | 0.20 | -0.14 | -0.54 | 0.02 | -1.22 | -0.14 | -0.54 |
| 2020 | 0.19 | -0.45 | -0.75 | 0.94 | 0.09 | -0.45 | -0.75 |
| 2021 | 0.15 | -0.16 | -0.51 | 0.65 | -0.37 | -0.16 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: -226% of the gross P&L (22% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.28% against 0.18%).
- Against the market: long side 0.18% a year (Sharpe 0.09), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 93%. Raw: long 8.03%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 0.14% | 0.12 | 0.27 |
| mid | -12% | -0.02% | -0.02 | 0.33 |
| high | 35% | 0.06% | 0.06 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | -0.106% | -59.1% | 1398 |
| VRX@2004-01-02 | BHC | 0.093% | 51.9% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.085% | -47.7% | 1847 |
| IMMU@2004-01-02 |  | 0.077% | 43.3% | 926 |
| PRTA@2012-12-21 | PRTA | 0.076% | 42.5% | 1893 |
| MNK@2013-07-01 | MNK | 0.074% | 41.2% | 1257 |
| DVAX@2004-02-19 | DVAX | 0.071% | 39.5% | 1008 |
| FCEL@2004-01-02 | FCEL | -0.070% | -39.4% | 271 |
| APPY@2007-08-28 | RIOT | 0.065% | 36.3% | 414 |
| ITCI@2014-01-31 | ITCI | -0.063% | -35.3% | 1584 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00333 | 295.4% | -0.9853% | -55.2% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.02042 | 27.4% | 0.5594% | 31.3% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.02384 | -22.6% | 0.5377% | 30.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.01098 | 47.2% | -0.5179% | -29.0% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.04545 | 11.2% | 0.5081% | 28.5% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00679 | 64.4% | 0.4373% | 24.5% |  |
| 2018-07-05 | MJES@2005-01-26 | COOL | -0.03525 | 11.8% | -0.4163% | -23.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00477 | -86.4% | -0.4117% | -23.1% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00300 | 130.0% | -0.3895% | -21.8% |  |
| 2017-11-13 | TACX@2004-01-27 | HMNY | 0.01838 | 20.1% | 0.3687% | 20.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: 1478% of the gross P&L (17% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.13% against -0.08%).
- Against the market: long side -1.79% a year (Sharpe -0.45), short side 1.71% (Sharpe 0.42; positive = its names lagged the market); long share 2107%. Raw: long 6.08%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -966% | 0.78% | 0.28 | 0.24 |
| mid | 182% | -0.15% | -0.04 | 0.31 |
| high | 884% | -0.71% | -0.25 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.460% | -570.1% | 106 |
| TSLA@2010-06-29 | TSLA | 0.247% | -306.6% | 1417 |
| AVII@2004-01-02 | SRPT | -0.242% | 300.6% | 649 |
| MNK@2013-07-01 | MNK | 0.214% | -265.2% | 441 |
| VVUS@2004-01-02 | VVUS | -0.202% | 251.0% | 233 |
| BIIB@2004-01-02 | BIIB | -0.188% | 232.7% | 765 |
| CCXI@2012-02-08 | CCXI | 0.169% | -209.2% | 63 |
| OMER@2009-10-08 | OMER | -0.164% | 202.9% | 380 |
| CODX@2017-07-12 | CODX | -0.162% | 201.5% | 86 |
| SLDB@2018-01-26 | SLDB | -0.161% | 199.3% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.02745 | 77.5% | -2.1283% | 264.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.03135 | -61.9% | 1.9419% | -241.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03245 | 57.0% | 1.8494% | -229.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01969 | 73.9% | -1.4543% | 180.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01640 | 87.0% | -1.4272% | 177.2% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.02612 | 45.9% | -1.1990% | 148.9% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.02559 | -44.4% | 1.1375% | -141.3% |  |
| 2019-06-03 | CY@2004-01-02 | CY | 0.04304 | 23.8% | 1.0266% | -127.5% |  |
| 2020-02-10 | ENR@2004-01-02 | EPC | 0.03720 | 27.5% | 1.0239% | -127.1% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.04770 | 21.2% | -1.0117% | 125.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | -0.03 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **81,923**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
