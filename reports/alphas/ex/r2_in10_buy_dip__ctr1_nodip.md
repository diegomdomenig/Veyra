# r2_in10_buy_dip__ctr1_nodip

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); diagnostic, the complement: signed size ln((1 + bps) / 2) on the purchases WITHOUT a fall (Z > -2), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.95 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.83 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 126% / 21% / 19% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.63% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.68 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.69 | 0.68 |
| residual Sharpe after momentum and reversal | 0.95 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.58 |
| rank IC x 100 | 0.49 | 0.03 |
| IC t-stat | 2.88 | 0.20 |
| P&L t-stat, gross, unsmoothed | 2.01 | 2.04 |
| Sharpe, gross, best-net half-life | 0.88 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.95** | 0.09 | -0.07 | 0.08 |
| unsmoothed (h0) | 0.69 | 0.75 | 0.07 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.08 | 0.14 | 0.01 | -0.04 | 0.03 | 0.20 | 0.14 | 0.13 | 0.04 | -0.16 | -0.17 | -0.20 | -0.17 | 0.14 | 0.12 | 0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.69 | -0.85% | 2.28% | 18.1% |
| 2 | -0.06 | 0.72 | -0.14% | 1.54% | 12.2% |
| 5 | -0.02 | 0.63 | -0.04% | 1.12% | 8.9% |
| 10 | 0.16 | 0.69 | 0.31% | 0.80% | 6.3% |
| 20 | 0.38 | 0.83 | 0.71% | 0.59% | 4.7% |
| 40 | 0.49 | 0.88 | 0.88% | 0.44% | 3.5% |
| 60 | 0.52 | 0.88 | 0.92% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.53 | 0.46 | 0.48 | 0.54 | 0.47 | 0.53 | 0.62 | 0.56 | 0.63 | 0.62 | 0.58 | 0.58 | 0.58 | 0.59 | 0.60 | 0.54 | 0.52 | 0.52 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 1.09 | 0.82 | 1.76 | 0.97 | 1.09 | 0.82 |
| 2013 | 0.35 | -0.58 | -1.06 | -0.63 | -1.96 | -0.58 | -1.06 |
| 2014 | 1.02 | 0.18 | -0.28 | -0.08 | -1.47 | 0.18 | -0.28 |
| 2015 | 0.94 | 0.99 | 0.57 | -0.52 | -1.52 | 0.99 | 0.57 |
| 2016 | -0.12 | 1.39 | 0.95 | 1.50 | 0.49 | 1.39 | 0.95 |
| 2017 | 0.55 | 1.62 | 1.19 | 0.98 | -0.26 | 1.62 | 1.19 |
| 2018 | -0.05 | 0.93 | 0.52 | 0.17 | -1.06 | 0.93 | 0.52 |
| 2019 | 1.10 | 1.53 | 1.15 | 0.72 | -0.49 | 1.53 | 1.15 |
| 2020 | -0.50 | 1.40 | 1.15 | 1.62 | 0.80 | 1.40 | 1.15 |
| 2021 | 1.09 | -0.26 | -0.66 | 0.43 | -0.66 | -0.26 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: 126% of the gross P&L (21% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.32% against 1.56%).
- Against the market: long side 0.93% a year (Sharpe 0.60), short side 0.63% (Sharpe 0.35; positive = its names lagged the market); long share 60%. Raw: long 8.81%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.81% | 0.65 | 0.32 |
| mid | 2% | 0.02% | 0.02 | 0.30 |
| high | 47% | 0.73% | 0.71 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.172% | 11.0% | 2328 |
| OPK@2007-06-13 | OPK | 0.128% | 8.2% | 1321 |
| LC@2014-12-11 | LC | -0.091% | -5.8% | 817 |
| BLNK@2018-02-14 | BLNK | 0.090% | 5.8% | 336 |
| MDCO@2004-01-02 |  | 0.071% | 4.6% | 2034 |
| ORI@2004-01-02 | ORI | -0.067% | -4.3% | 2517 |
| MNK@2013-07-01 | MNK | 0.063% | 4.1% | 1302 |
| FAST@2004-01-02 | FAST | -0.063% | -4.1% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.061% | 3.9% | 1595 |
| DALw@2007-04-26 | DAL | -0.060% | -3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01030 | 199.7% | 2.0573% | 13.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00215 | 193.5% | 0.4159% | 2.7% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00582 | -64.0% | -0.3727% | -2.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00312 | 87.7% | 0.2734% | 1.8% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00425 | -64.1% | 0.2723% | 1.7% |  |
| 2018-03-28 | SRNE@2013-10-25 | SRNE | 0.00980 | -27.0% | -0.2643% | -1.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00544 | 47.8% | -0.2601% | -1.7% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00497 | -50.5% | 0.2509% | 1.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00304 | -81.2% | -0.2469% | -1.6% | yes |
| 2016-12-30 | OPK@2007-06-13 | OPK | -0.01305 | -18.8% | 0.2460% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 101% of the gross P&L (38% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.40% against 1.67%).
- Against the market: long side 0.87% a year (Sharpe 0.37), short side 0.81% (Sharpe 0.34; positive = its names lagged the market); long share 52%. Raw: long 8.98%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.20% | 0.74 | 0.30 |
| mid | 24% | 0.40% | 0.21 | 0.29 |
| high | 4% | 0.07% | 0.05 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.235% | 14.1% | 2187 |
| AXK@2004-01-02 | AXDX | 0.133% | 8.0% | 1215 |
| VCG@2005-02-09 | WIN | -0.124% | -7.4% | 1290 |
| KOD@2018-10-04 | KOD | 0.117% | 7.0% | 445 |
| BAS@2005-12-09 | BAS | -0.098% | -5.9% | 1330 |
| ARVN@2018-09-27 | ARVN | 0.097% | 5.8% | 466 |
| NVAX@2004-01-02 | NVAX | -0.091% | -5.4% | 926 |
| HEI@2004-01-02 | HEI | -0.089% | -5.3% | 2373 |
| HTI@2004-11-01 | HALO | 0.088% | 5.3% | 2373 |
| CADE@2017-04-13 | CADE | -0.088% | -5.3% | 720 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01227 | 199.7% | 2.4510% | 14.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00984 | 95.1% | 0.9349% | 5.6% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.01862 | 35.5% | -0.6610% | -4.0% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00798 | 67.6% | 0.5398% | 3.2% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | -0.01160 | 39.3% | -0.4559% | -2.7% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.02467 | 18.1% | 0.4473% | 2.7% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.01378 | -32.3% | 0.4459% | 2.7% |  |
| 2015-10-28 | SLCA@2012-02-01 | SLCA | 0.01973 | 22.3% | 0.4407% | 2.6% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01234 | -34.4% | 0.4247% | 2.6% |  |
| 2020-07-27 | OMAM@2014-10-09 | BSIG | 0.02592 | 16.2% | 0.4198% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.27 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **41,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
