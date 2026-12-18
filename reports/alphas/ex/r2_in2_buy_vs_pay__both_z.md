# r2_in2_buy_vs_pay__both_z

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / 1.5) + ln((1 + bps of market cap) / 2) (IN1's signed scale added), decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.84 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.78 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 180% / 25% / 61% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.80 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0028 / -2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.63 | 0.57 |
| residual Sharpe after momentum and reversal | 0.84 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.57 |
| rank IC x 100 | 0.52 | 0.02 |
| IC t-stat | 3.80 | 0.18 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.74 |
| Sharpe, gross, best-net half-life | 0.83 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.83 | **0.84** | 0.04 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.63 | 0.70 | 0.02 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | 0.11 | -0.07 | -0.00 | 0.06 | 0.08 | 0.02 | 0.09 | 0.00 | -0.06 | -0.10 | -0.17 | -0.10 | 0.08 | 0.05 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.63 | 0.03% | 1.03% | 8.2% |
| 2 | 0.11 | 0.60 | 0.23% | 0.76% | 6.1% |
| 5 | 0.21 | 0.65 | 0.43% | 0.65% | 5.1% |
| 10 | 0.33 | 0.72 | 0.67% | 0.56% | 4.4% |
| 20 | 0.42 | 0.78 | 0.85% | 0.47% | 3.7% |
| 40 | 0.48 | 0.81 | 0.95% | 0.39% | 3.1% |
| 60 | 0.51 | 0.83 | 1.00% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.51 | 0.51 | 0.50 | 0.51 | 0.52 | 0.52 | 0.51 | 0.49 | 0.49 | 0.49 | 0.48 | 0.50 | 0.48 | 0.48 | 0.45 | 0.43 | 0.44 | 0.45 | 0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 0.72 | 0.45 | 0.50 | -0.08 | 0.72 | 0.45 |
| 2013 | 0.37 | -0.78 | -1.13 | -0.66 | -1.38 | -0.78 | -1.13 |
| 2014 | 1.10 | 0.87 | 0.49 | -0.13 | -0.82 | 0.87 | 0.49 |
| 2015 | 0.79 | 0.36 | 0.04 | 0.22 | -0.36 | 0.36 | 0.04 |
| 2016 | -0.14 | 2.38 | 2.05 | 0.79 | 0.20 | 2.38 | 2.05 |
| 2017 | 0.36 | 0.64 | 0.32 | 1.54 | 0.93 | 0.64 | 0.32 |
| 2018 | 0.10 | -0.04 | -0.37 | 0.28 | -0.44 | -0.04 | -0.37 |
| 2019 | 0.33 | 2.12 | 1.85 | 1.52 | 0.93 | 2.12 | 1.85 |
| 2020 | 0.23 | 1.85 | 1.54 | 2.15 | 1.59 | 1.85 | 1.54 |
| 2021 | 1.62 | -0.49 | -0.81 | -0.47 | -1.09 | -0.49 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.83

- Top 1% of name-days: 180% of the gross P&L (25% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.39% against 1.60%).
- Against the market: long side 1.07% a year (Sharpe 0.50), short side 0.52% (Sharpe 0.27; positive = its names lagged the market); long share 67%. Raw: long 8.95%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.82% | 0.50 | 0.36 |
| mid | -5% | -0.08% | -0.05 | 0.32 |
| high | 54% | 0.87% | 0.88 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.172% | 10.7% | 2328 |
| BLNK@2018-02-14 | BLNK | 0.158% | 9.9% | 336 |
| MNK@2013-07-01 | MNK | 0.132% | 8.2% | 1302 |
| ITCI@2014-01-31 | ITCI | 0.120% | 7.5% | 1595 |
| TDG@2006-03-15 | TDG | 0.111% | 6.9% | 2517 |
| UPWK@2018-10-03 | UPWK | 0.109% | 6.8% | 568 |
| MDCO@2004-01-02 |  | 0.103% | 6.4% | 2034 |
| LC@2014-12-11 | LC | -0.101% | -6.3% | 819 |
| CWH@2016-10-07 | CWH | 0.085% | 5.3% | 1070 |
| CD@2004-01-02 | CAR | 0.082% | 5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00739 | 199.7% | 1.4759% | 9.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00509 | 193.5% | 0.9851% | 6.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00689 | -81.2% | -0.5596% | -3.5% | yes |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00942 | 51.3% | 0.4832% | 3.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00882 | 47.8% | -0.4219% | -2.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00438 | 87.7% | 0.3843% | 2.4% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00586 | -64.1% | 0.3756% | 2.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00331 | 112.2% | 0.3707% | 2.3% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00788 | 45.9% | 0.3615% | 2.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00739 | 48.3% | 0.3571% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: 216% of the gross P&L (31% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.27% against 1.31%).
- Against the market: long side 0.73% a year (Sharpe 0.30), short side 0.58% (Sharpe 0.26; positive = its names lagged the market); long share 56%. Raw: long 8.61%, short -7.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.08% | 0.67 | 0.35 |
| mid | 0% | 0.00% | 0.00 | 0.32 |
| high | 17% | 0.23% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.124% | 9.4% | 2328 |
| ARVN@2018-09-27 | ARVN | 0.113% | 8.6% | 525 |
| MDCO@2004-01-02 |  | 0.111% | 8.5% | 2034 |
| KOD@2018-10-04 | KOD | 0.107% | 8.2% | 504 |
| LC@2014-12-11 | LC | -0.107% | -8.2% | 819 |
| GTHX@2017-05-17 | GTHX | 0.104% | 8.0% | 861 |
| REXX@2007-07-25 | REXX | -0.103% | -7.9% | 839 |
| MNK@2013-07-01 | MNK | 0.094% | 7.2% | 1302 |
| MDCA@2004-01-02 | MDCA | 0.093% | 7.1% | 692 |
| AXK@2004-01-02 | AXDX | 0.085% | 6.5% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00678 | 199.7% | 1.3545% | 10.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00601 | 95.1% | 0.5709% | 4.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00581 | -81.2% | -0.4713% | -3.6% | yes |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00915 | 47.8% | -0.4376% | -3.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00636 | 67.6% | 0.4297% | 3.3% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00730 | 47.3% | 0.3449% | 2.6% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00624 | -49.8% | -0.3104% | -2.4% |  |
| 2017-06-23 | PTLA@2013-05-22 | PTLA | 0.00666 | 46.6% | 0.3099% | 2.4% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00621 | -49.6% | -0.3080% | -2.3% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00732 | -42.0% | -0.3076% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.44 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **22,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
