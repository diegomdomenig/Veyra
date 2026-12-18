# r2_in2_buy_vs_pay__ctr0p5_z_opt0p25

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); signed x = ln((1 + r) / (1 + centre)) (ln(1 + r) capped at ln 6), centre 0.5, options valued at 0.25 of the stock price, decayed over 60 sessions, z-scored.

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.62 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 187% / 23% / 64% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.31% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.67 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.50 | 0.44 |
| residual Sharpe after momentum and reversal | 0.62 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.65 |
| rank IC x 100 | 0.00 | -0.03 |
| IC t-stat | 0.02 | -0.28 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.38 |
| Sharpe, gross, best-net half-life | 0.64 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.62** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.50 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.02 | -0.08 | 0.04 | 0.01 | -0.05 | -0.06 | 0.01 | 0.02 | 0.06 | -0.01 | -0.02 | 0.01 | -0.01 | 0.03 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.50 | -0.26% | 0.99% | 7.8% |
| 2 | -0.03 | 0.48 | -0.06% | 0.74% | 5.9% |
| 5 | 0.05 | 0.51 | 0.11% | 0.63% | 5.0% |
| 10 | 0.14 | 0.56 | 0.27% | 0.54% | 4.3% |
| 20 | 0.20 | 0.58 | 0.37% | 0.46% | 3.6% |
| 40 | 0.25 | 0.60 | 0.45% | 0.38% | 3.0% |
| 60 | 0.30 | 0.64 | 0.53% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.02 | -0.02 | -0.02 | -0.00 | 0.00 | -0.03 | -0.04 | -0.05 | -0.05 | -0.06 | -0.08 | -0.07 | -0.10 | -0.11 | -0.17 | -0.17 | -0.16 | -0.18 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.27 | 0.00 | 0.03 | -0.54 | 0.27 | 0.00 |
| 2013 | -0.02 | -0.76 | -1.12 | -0.06 | -0.71 | -0.76 | -1.12 |
| 2014 | 0.10 | 0.64 | 0.25 | 0.18 | -0.52 | 0.64 | 0.25 |
| 2015 | -0.29 | 0.55 | 0.21 | -0.46 | -1.10 | 0.55 | 0.21 |
| 2016 | -0.16 | 2.34 | 1.99 | 1.15 | 0.54 | 2.34 | 1.99 |
| 2017 | 0.37 | 0.44 | 0.07 | 1.57 | 0.92 | 0.44 | 0.07 |
| 2018 | -0.22 | -0.94 | -1.30 | 0.10 | -0.64 | -0.94 | -1.30 |
| 2019 | -0.27 | 1.79 | 1.49 | 1.09 | 0.45 | 1.79 | 1.49 |
| 2020 | 0.14 | 1.67 | 1.32 | 0.96 | 0.38 | 1.67 | 1.32 |
| 2021 | 0.01 | -0.10 | -0.46 | 0.30 | -0.36 | -0.10 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: 187% of the gross P&L (23% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 0.99% against 1.12%).
- Against the market: long side 0.79% a year (Sharpe 0.38), short side 0.31% (Sharpe 0.19; positive = its names lagged the market); long share 72%. Raw: long 8.68%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.43% | 0.35 | 0.33 |
| mid | 28% | 0.31% | 0.23 | 0.32 |
| high | 34% | 0.38% | 0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.156% | 13.9% | 336 |
| AVII@2004-01-02 | SRPT | 0.137% | 12.2% | 2328 |
| ITCI@2014-01-31 | ITCI | 0.114% | 10.1% | 1595 |
| MNK@2013-07-01 | MNK | 0.107% | 9.5% | 1302 |
| UPWK@2018-10-03 | UPWK | 0.103% | 9.2% | 568 |
| TDG@2006-03-15 | TDG | 0.101% | 9.0% | 2517 |
| LC@2014-12-11 | LC | -0.100% | -8.9% | 819 |
| MDCO@2004-01-02 |  | 0.089% | 8.0% | 2034 |
| FFIN@2004-01-02 | FFIN | 0.086% | 7.7% | 2517 |
| TROX@2012-06-18 | TROX | -0.071% | -6.3% | 1658 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00696 | 199.7% | 1.3908% | 12.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00483 | 193.5% | 0.9345% | 8.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00640 | -81.2% | -0.5197% | -4.6% | yes |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.00771 | 51.3% | 0.3954% | 3.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00593 | -64.1% | 0.3801% | 3.4% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.00784 | 47.8% | -0.3749% | -3.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00723 | 48.3% | 0.3493% | 3.1% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00648 | -49.8% | -0.3226% | -2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00366 | 87.7% | -0.3206% | -2.9% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.00655 | 45.9% | 0.3008% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: 247% of the gross P&L (30% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.98% against 0.97%).
- Against the market: long side 0.45% a year (Sharpe 0.18), short side 0.51% (Sharpe 0.26; positive = its names lagged the market); long share 46%. Raw: long 8.33%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.65% | 0.51 | 0.32 |
| mid | 17% | 0.16% | 0.11 | 0.32 |
| high | 16% | 0.16% | 0.14 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARVN@2018-09-27 | ARVN | 0.123% | 12.6% | 525 |
| MDCA@2004-01-02 | MDCA | 0.103% | 10.6% | 692 |
| MDCO@2004-01-02 |  | 0.101% | 10.3% | 2034 |
| GTHX@2017-05-17 | GTHX | 0.099% | 10.2% | 861 |
| KOD@2018-10-04 | KOD | 0.099% | 10.2% | 504 |
| LC@2014-12-11 | LC | -0.090% | -9.3% | 819 |
| AXK@2004-01-02 | AXDX | 0.089% | 9.2% | 1302 |
| AVII@2004-01-02 | SRPT | 0.085% | 8.7% | 2328 |
| MNK@2013-07-01 | MNK | 0.083% | 8.5% | 1302 |
| FFIN@2004-01-02 | FFIN | 0.081% | 8.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00587 | 199.7% | 1.1718% | 12.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00693 | 95.1% | 0.6590% | 6.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00533 | -81.2% | -0.4330% | -4.5% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00649 | -49.6% | -0.3222% | -3.3% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00648 | 47.3% | 0.3064% | 3.2% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00610 | -49.8% | -0.3037% | -3.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00462 | -64.1% | 0.2960% | 3.0% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00558 | -51.4% | -0.2865% | -2.9% |  |
| 2016-05-06 | ENDP@2004-01-02 | ENDP | -0.00727 | -39.2% | 0.2848% | 2.9% |  |
| 2017-04-20 | ASPS@2009-08-10 | ASPS | 0.00667 | -42.0% | -0.2802% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.19 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **23,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
