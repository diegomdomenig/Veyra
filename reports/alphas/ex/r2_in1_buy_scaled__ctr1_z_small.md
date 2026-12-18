# r2_in1_buy_scaled__ctr1_z_small

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; signed size ln((1 + bps) / (1 + centre)), centre 1 bp, decayed over 40 sessions, z-scored, traded in the less liquid half only.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.75 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.79 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 186% / 28% / 7% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.79 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0046 / -1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 4.4% |
| cost-model cost a year | 2.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.32% / 0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.55 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.56 | 0.54 |
| residual Sharpe after momentum and reversal | 0.75 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.59 |
| rank IC x 100 | 0.42 | 0.05 |
| IC t-stat | 3.79 | 0.47 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.71 |
| Sharpe, gross, best-net half-life | 0.67 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.31 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.67 | **0.75** | -0.03 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.65 | -0.03 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.06 | 0.06 | 0.01 | -0.07 | 0.06 | -0.05 | 0.05 | -0.00 | -0.05 | 0.01 | 0.01 | -0.07 | 0.03 | 0.03 | 0.03 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.56 | -0.17% | 1.55% | 12.3% |
| 2 | 0.01 | 0.47 | 0.02% | 1.07% | 8.5% |
| 5 | 0.11 | 0.52 | 0.31% | 0.86% | 6.9% |
| 10 | 0.26 | 0.62 | 0.68% | 0.70% | 5.5% |
| 20 | 0.35 | 0.67 | 0.90% | 0.55% | 4.4% |
| 40 | 0.30 | 0.59 | 0.75% | 0.45% | 3.5% |
| 60 | 0.25 | 0.52 | 0.60% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.41 | 0.42 | 0.44 | 0.46 | 0.44 | 0.45 | 0.47 | 0.49 | 0.48 | 0.49 | 0.49 | 0.51 | 0.52 | 0.54 | 0.56 | 0.53 | 0.56 | 0.55 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 0.90 | 0.59 | 0.74 | 0.06 | 0.90 | 0.59 |
| 2013 | 0.43 | -1.06 | -1.40 | -0.83 | -1.51 | -1.06 | -1.40 |
| 2014 | 0.62 | 0.76 | 0.38 | 0.20 | -0.57 | 0.76 | 0.38 |
| 2015 | 0.91 | 0.53 | 0.22 | -0.55 | -1.18 | 0.53 | 0.22 |
| 2016 | 0.23 | 1.05 | 0.72 | 0.65 | 0.05 | 1.05 | 0.72 |
| 2017 | 0.34 | 0.62 | 0.33 | 1.33 | 0.69 | 0.62 | 0.33 |
| 2018 | 0.10 | 0.32 | -0.01 | 0.67 | 0.01 | 0.32 | -0.01 |
| 2019 | 0.39 | 2.23 | 1.95 | 2.20 | 1.63 | 2.23 | 1.95 |
| 2020 | 0.07 | 1.74 | 1.43 | 1.29 | 0.72 | 1.74 | 1.43 |
| 2021 | 0.68 | -0.88 | -1.19 | -0.25 | -0.77 | -0.88 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.67

- Top 1% of name-days: 186% of the gross P&L (28% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.93% against 1.70%).
- Against the market: long side 1.32% a year (Sharpe 0.39), short side 0.39% (Sharpe 0.13; positive = its names lagged the market); long share 77%. Raw: long 9.19%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.31% | 0.55 | 0.67 |
| mid | 23% | 0.39% | 0.24 | 0.32 |
| high | 1% | 0.01% | 0.09 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.180% | 10.6% | 1655 |
| AXK@2004-01-02 | AXDX | 0.147% | 8.6% | 1301 |
| ARVN@2018-09-27 | ARVN | 0.137% | 8.1% | 524 |
| KOD@2018-10-04 | KOD | 0.135% | 7.9% | 459 |
| CAS@2004-01-02 | CAS | -0.133% | -7.8% | 794 |
| MTDR@2012-02-02 | MTDR | -0.125% | -7.3% | 1936 |
| REXX@2007-07-25 | REXX | -0.119% | -7.0% | 838 |
| HGO@2006-07-26 | HUSA | -0.110% | -6.5% | 83 |
| CUTR@2004-03-31 | CUTR | 0.106% | 6.2% | 1006 |
| AVEO@2010-03-12 | AVEO | -0.101% | -5.9% | 355 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00919 | -81.2% | -0.7461% | -4.4% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00364 | 193.5% | 0.7051% | 4.1% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.01267 | -49.8% | -0.6308% | -3.7% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.01239 | -49.6% | -0.6146% | -3.6% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01613 | -37.9% | -0.6117% | -3.6% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.01414 | -42.0% | -0.5943% | -3.5% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01631 | -36.0% | -0.5871% | -3.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00892 | -62.3% | -0.5557% | -3.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00582 | 95.1% | 0.5528% | 3.2% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.01188 | 45.9% | 0.5455% | 3.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: 117% of the gross P&L (30% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.91% against 1.63%).
- Against the market: long side 1.38% a year (Sharpe 0.36), short side 0.25% (Sharpe 0.08; positive = its names lagged the market); long share 84%. Raw: long 9.25%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 88% | 1.44% | 0.55 | 0.68 |
| mid | 12% | 0.19% | 0.10 | 0.32 |
| high | -0% | -0.00% | -0.53 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.258% | 15.9% | 1301 |
| REXX@2007-07-25 | REXX | -0.211% | -13.0% | 838 |
| AAOI@2013-09-26 | AAOI | 0.176% | 10.8% | 1121 |
| KOD@2018-10-04 | KOD | 0.166% | 10.2% | 394 |
| AAVL@2014-07-31 | ADVM | -0.164% | -10.1% | 648 |
| ASPS@2009-08-10 | ASPS | 0.164% | 10.1% | 1886 |
| TROX@2012-06-18 | TROX | 0.155% | 9.5% | 1487 |
| MTDR@2012-02-02 | MTDR | -0.141% | -8.6% | 614 |
| MDCA@2004-01-02 | MDCA | 0.135% | 8.3% | 691 |
| EPZM@2013-05-31 | EPZM | -0.132% | -8.1% | 1783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.02300 | -62.3% | -1.4330% | -8.8% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.03697 | 18.1% | 0.6702% | 4.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00672 | 95.1% | 0.6388% | 3.9% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.02886 | 21.7% | 0.6272% | 3.9% |  |
| 2021-11-04 | RCII@2004-01-02 | RCII | -0.03348 | -18.4% | 0.6160% | 3.8% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.01307 | 46.6% | 0.6086% | 3.7% |  |
| 2019-07-23 | ITCI@2014-01-31 | ITCI | 0.01890 | -31.6% | -0.5979% | -3.7% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01606 | -36.0% | -0.5781% | -3.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00699 | -81.2% | -0.5677% | -3.5% | yes |
| 2012-08-07 | DCO@2004-01-02 | DCO | 0.01937 | 28.4% | 0.5509% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.26 | -3.85 |

## Trials

Trials in this window, every evaluation counted: **14,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
