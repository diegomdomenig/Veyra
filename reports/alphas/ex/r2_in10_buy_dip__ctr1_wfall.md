# r2_in10_buy_dip__ctr1_wfall

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); no threshold: signed size ln((1 + bps) / 2) times clip(1 - Z, 0, 4) / 2 (0 after a rise of Z >= 1, 1 at Z = -1, 2 at Z <= -3) on every purchase with a fall measure, L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.82 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 152% / 21% / 10% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.73 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.73 |
| residual Sharpe after momentum and reversal | 0.82 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.62 |
| rank IC x 100 | 0.35 | -0.01 |
| IC t-stat | 2.15 | -0.10 |
| P&L t-stat, gross, unsmoothed | 2.21 | 2.23 |
| Sharpe, gross, best-net half-life | 0.74 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.74 | **0.82** | 0.09 | -0.08 | 0.08 |
| unsmoothed (h0) | 0.73 | 0.84 | 0.06 | -0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.06 | 0.15 | -0.00 | -0.04 | 0.00 | 0.21 | 0.15 | 0.13 | 0.02 | -0.14 | -0.17 | -0.21 | -0.17 | 0.13 | 0.13 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.73 | -0.74% | 2.26% | 17.9% |
| 2 | -0.10 | 0.68 | -0.22% | 1.55% | 12.3% |
| 5 | -0.01 | 0.62 | -0.03% | 1.12% | 8.9% |
| 10 | 0.13 | 0.66 | 0.25% | 0.81% | 6.4% |
| 20 | 0.29 | 0.73 | 0.54% | 0.59% | 4.7% |
| 40 | 0.35 | 0.73 | 0.63% | 0.45% | 3.6% |
| 60 | 0.38 | 0.74 | 0.67% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.41 | 0.37 | 0.36 | 0.42 | 0.48 | 0.47 | 0.53 | 0.56 | 0.52 | 0.57 | 0.50 | 0.54 | 0.47 | 0.57 | 0.54 | 0.52 | 0.57 | 0.65 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.76 | 0.49 | 1.89 | 1.08 | 0.76 | 0.49 |
| 2013 | 0.29 | 0.19 | -0.28 | 0.13 | -1.14 | 0.19 | -0.28 |
| 2014 | 0.99 | 0.13 | -0.31 | -0.39 | -1.79 | 0.13 | -0.31 |
| 2015 | 0.82 | 1.70 | 1.29 | -0.02 | -1.03 | 1.70 | 1.29 |
| 2016 | -0.43 | 0.60 | 0.17 | 1.76 | 0.79 | 0.60 | 0.17 |
| 2017 | 0.56 | 1.29 | 0.86 | 0.42 | -0.86 | 1.29 | 0.86 |
| 2018 | -0.24 | 0.95 | 0.52 | -0.28 | -1.60 | 0.95 | 0.52 |
| 2019 | 0.66 | 1.49 | 1.11 | 0.92 | -0.28 | 1.49 | 1.11 |
| 2020 | -0.27 | 0.97 | 0.70 | 1.36 | 0.59 | 0.97 | 0.70 |
| 2021 | 0.71 | -0.68 | -1.05 | 0.35 | -0.72 | -0.68 | -1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.74

- Top 1% of name-days: 152% of the gross P&L (21% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.14% against 1.32%).
- Against the market: long side 0.99% a year (Sharpe 0.58), short side 0.34% (Sharpe 0.18; positive = its names lagged the market); long share 75%. Raw: long 8.86%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.94% | 0.65 | 0.33 |
| mid | -14% | -0.19% | -0.13 | 0.30 |
| high | 43% | 0.57% | 0.51 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.160% | 12.2% | 2328 |
| OPK@2007-06-13 | OPK | 0.106% | 8.0% | 1321 |
| LC@2014-12-11 | LC | -0.103% | -7.8% | 816 |
| BLNK@2018-02-14 | BLNK | 0.089% | 6.7% | 336 |
| CAS@2004-01-02 | CAS | -0.071% | -5.4% | 794 |
| AXK@2004-01-02 | AXDX | 0.070% | 5.3% | 1302 |
| MNK@2013-07-01 | MNK | 0.069% | 5.2% | 1302 |
| ORI@2004-01-02 | ORI | -0.066% | -5.0% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.065% | -4.9% | 985 |
| FFIN@2004-01-02 | FFIN | -0.061% | -4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01037 | 199.7% | 2.0716% | 15.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00263 | 193.5% | 0.5079% | 3.9% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00591 | -64.0% | -0.3782% | -2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00372 | 87.7% | 0.3264% | 2.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00596 | 47.8% | -0.2850% | -2.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00404 | -64.1% | 0.2594% | 2.0% |  |
| 2018-03-28 | SRNE@2013-10-25 | SRNE | 0.00931 | -27.0% | -0.2512% | -1.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00308 | -81.2% | -0.2496% | -1.9% | yes |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00485 | -50.5% | 0.2450% | 1.9% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00678 | -36.0% | -0.2441% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.73

- Top 1% of name-days: 110% of the gross P&L (38% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.48% against 1.75%).
- Against the market: long side 1.07% a year (Sharpe 0.43), short side 0.70% (Sharpe 0.27; positive = its names lagged the market); long share 60%. Raw: long 9.36%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.43% | 0.84 | 0.30 |
| mid | 17% | 0.31% | 0.16 | 0.29 |
| high | 1% | 0.02% | 0.01 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.248% | 14.1% | 2192 |
| VCG@2005-02-09 | WIN | -0.123% | -7.0% | 1291 |
| ASPS@2009-08-10 | ASPS | 0.118% | 6.7% | 2130 |
| AXK@2004-01-02 | AXDX | 0.117% | 6.7% | 1226 |
| BAS@2005-12-09 | BAS | -0.115% | -6.6% | 1321 |
| KOD@2018-10-04 | KOD | 0.108% | 6.2% | 448 |
| ARVN@2018-09-27 | ARVN | 0.105% | 6.0% | 469 |
| NVAX@2004-01-02 | NVAX | -0.097% | -5.6% | 931 |
| FRAN@2011-07-22 | FRAN | 0.089% | 5.1% | 1357 |
| HTI@2004-11-01 | HALO | 0.084% | 4.8% | 2380 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01127 | 199.7% | 2.2509% | 12.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01115 | 95.1% | 1.0601% | 6.1% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.02092 | 35.5% | -0.7426% | -4.2% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00938 | 67.6% | 0.6343% | 3.6% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01187 | 39.3% | -0.4666% | -2.7% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.01332 | -32.3% | 0.4308% | 2.5% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02230 | 18.1% | 0.4044% | 2.3% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01172 | -34.4% | 0.4034% | 2.3% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.00894 | 44.1% | 0.3942% | 2.3% |  |
| 2020-07-27 | OMAM@2014-10-09 | BSIG | 0.02403 | 16.2% | 0.3891% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.17 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **41,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
