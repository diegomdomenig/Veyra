# r2_in10_buy_dip__ctr1_mid

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps) / 2) on the events with -1 < Z < 1 (no clear move), L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.97 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.88 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 25% / 28% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.89 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 1.12% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.61% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.66 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.40 | 0.46 |
| residual Sharpe after momentum and reversal | 0.97 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.56 |
| rank IC x 100 | 0.33 | 0.00 |
| IC t-stat | 1.89 | 0.00 |
| P&L t-stat, gross, unsmoothed | 1.21 | 1.40 |
| Sharpe, gross, best-net half-life | 0.89 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.38 |
| best-net half-life | 60 | 40 |
| style R² | 0.11 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.90 | **0.97** | 0.09 | -0.08 | 0.06 |
| unsmoothed (h0) | 0.40 | 0.46 | 0.08 | -0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.07 | 0.15 | 0.01 | -0.03 | 0.03 | 0.21 | 0.10 | 0.15 | 0.02 | -0.17 | -0.16 | -0.19 | -0.16 | 0.13 | 0.11 | 0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.40 | -1.30% | 2.12% | 16.8% |
| 2 | -0.10 | 0.61 | -0.24% | 1.50% | 11.9% |
| 5 | 0.08 | 0.68 | 0.19% | 1.16% | 9.2% |
| 10 | 0.32 | 0.77 | 0.71% | 0.76% | 6.1% |
| 20 | 0.51 | 0.90 | 1.07% | 0.57% | 4.5% |
| 40 | 0.56 | 0.90 | 1.12% | 0.43% | 3.4% |
| 60 | 0.57 | 0.89 | 1.12% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.51 | 0.47 | 0.57 | 0.55 | 0.48 | 0.51 | 0.54 | 0.49 | 0.54 | 0.55 | 0.57 | 0.63 | 0.63 | 0.76 | 0.68 | 0.64 | 0.65 | 0.70 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.15 | 0.91 | 1.25 | 0.59 | 1.02 | 0.81 |
| 2013 | -0.16 | -0.21 | -0.63 | -0.54 | -1.91 | -0.07 | -0.47 |
| 2014 | 0.89 | 0.72 | 0.25 | -0.46 | -1.65 | 0.78 | 0.34 |
| 2015 | 1.04 | 1.42 | 1.04 | -1.39 | -2.36 | 1.31 | 0.95 |
| 2016 | -0.39 | 0.86 | 0.46 | 1.16 | 0.36 | 0.77 | 0.38 |
| 2017 | 0.57 | 0.69 | 0.27 | 0.91 | -0.19 | 0.77 | 0.36 |
| 2018 | -0.55 | 1.27 | 0.87 | -0.82 | -1.90 | 1.35 | 0.97 |
| 2019 | 1.18 | 1.96 | 1.59 | 1.02 | -0.04 | 2.48 | 2.12 |
| 2020 | -0.36 | 1.38 | 1.13 | 1.13 | 0.46 | 1.16 | 0.91 |
| 2021 | 1.19 | -0.54 | -0.90 | 0.63 | -0.36 | -0.60 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.90

- Top 1% of name-days: 120% of the gross P&L (25% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.56% against 1.80%).
- Against the market: long side 1.13% a year (Sharpe 0.60), short side 0.68% (Sharpe 0.33; positive = its names lagged the market); long share 62%. Raw: long 9.00%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.02% | 0.77 | 0.32 |
| mid | 4% | 0.07% | 0.05 | 0.30 |
| high | 39% | 0.71% | 0.65 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.178% | 9.9% | 2328 |
| OPK@2007-06-13 | OPK | 0.108% | 6.0% | 1317 |
| MNK@2013-07-01 | MNK | 0.108% | 6.0% | 1302 |
| BLNK@2018-02-14 | BLNK | 0.103% | 5.7% | 336 |
| ITCI@2014-01-31 | ITCI | 0.076% | 4.2% | 1595 |
| LC@2014-12-11 | LC | -0.074% | -4.1% | 813 |
| MDCO@2004-01-02 |  | 0.073% | 4.1% | 2034 |
| CAS@2004-01-02 | CAS | -0.072% | -4.0% | 794 |
| NGM@2019-04-04 | NGM | 0.072% | 4.0% | 442 |
| ETM@2004-01-02 | ETM | -0.070% | -3.9% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01284 | 199.7% | 2.5639% | 14.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00303 | 193.5% | 0.5869% | 3.3% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00859 | -64.0% | -0.5496% | -3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00495 | -81.2% | -0.4019% | -2.2% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00441 | 87.7% | 0.3870% | 2.2% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00658 | -50.5% | 0.3324% | 1.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00480 | 66.2% | -0.3179% | -1.8% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00664 | 47.8% | -0.3175% | -1.8% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00872 | -36.0% | -0.3140% | -1.7% |  |
| 2018-03-28 | SRNE@2013-10-25 | SRNE | 0.01152 | -27.0% | -0.3108% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 60% of the gross P&L (42% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.76% against 1.04%).
- Against the market: long side 0.61% a year (Sharpe 0.25), short side 0.44% (Sharpe 0.18; positive = its names lagged the market); long share 58%. Raw: long 8.45%, short -7.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 0.91% | 0.54 | 0.27 |
| mid | 10% | 0.11% | 0.06 | 0.26 |
| high | 1% | 0.01% | 0.01 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.299% | 28.9% | 1942 |
| VCG@2005-02-09 | WIN | -0.164% | -15.9% | 1170 |
| AXK@2004-01-02 | AXDX | 0.135% | 13.0% | 1061 |
| ARVN@2018-09-27 | ARVN | 0.132% | 12.7% | 418 |
| MTDR@2012-02-02 | MTDR | -0.123% | -11.9% | 1644 |
| VOG@2011-03-01 | EOX | -0.110% | -10.6% | 85 |
| KMRT@2004-01-02 | SHLD | 0.098% | 9.4% | 1290 |
| HTI@2004-11-01 | HALO | 0.096% | 9.3% | 2111 |
| ATNX@2017-06-14 | ATNX | 0.089% | 8.6% | 347 |
| FCEL@2004-01-02 | FCEL | 0.089% | 8.6% | 202 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01520 | 199.7% | 3.0369% | 29.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01495 | 95.1% | 1.4209% | 13.7% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | -0.02434 | 35.5% | -0.8642% | -8.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.01063 | 67.6% | 0.7186% | 6.9% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | -0.01832 | -34.4% | 0.6307% | 6.1% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | -0.01900 | -32.3% | 0.6147% | 5.9% |  |
| 2016-12-27 | ELGX@2004-01-02 | ELGX | 0.01913 | -26.7% | -0.5108% | -4.9% |  |
| 2020-11-09 | RL@2004-01-02 | RL | -0.02517 | 19.8% | -0.4983% | -4.8% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.01245 | 35.7% | 0.4439% | 4.3% |  |
| 2020-11-09 | CADE@2017-04-13 | CADE | -0.02748 | 15.8% | -0.4346% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.14 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **41,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
