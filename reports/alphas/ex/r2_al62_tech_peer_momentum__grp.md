# r2_al62_tech_peer_momentum__grp

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; similarity on CPC groups in place of subclasses, L = 21, all peers.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 15% / 74% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 5.3% |
| cost-model cost a year | 2.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.82% / -1.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.24 | -0.24 |
| residual Sharpe after momentum and reversal | 0.40 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.12 |
| rank IC x 100 | -0.20 | -0.23 |
| IC t-stat | -1.45 | -1.58 |
| P&L t-stat, gross, unsmoothed | -0.80 | -0.82 |
| Sharpe, gross, best-net half-life | 0.39 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.40** | 0.16 | -0.09 | 0.04 |
| unsmoothed (h0) | -0.24 | -0.17 | 0.03 | -0.10 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.05 | 0.02 | 0.00 | -0.04 | 0.15 | 0.05 | 0.08 | 0.03 | -0.10 | -0.09 | -0.10 | -0.08 | 0.08 | 0.04 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | -0.24 | -5.00% | 3.94% | 31.3% |
| 2 | -0.87 | -0.24 | -2.92% | 1.85% | 14.7% |
| 5 | -0.70 | -0.23 | -2.39% | 1.36% | 10.8% |
| 10 | -0.48 | -0.10 | -1.70% | 1.09% | 8.7% |
| 20 | -0.16 | 0.14 | -0.61% | 0.89% | 7.1% |
| 40 | 0.09 | 0.34 | 0.35% | 0.74% | 5.8% |
| 60 | 0.17 | 0.39 | 0.70% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.26 | -0.21 | -0.25 | -0.15 | -0.20 | -0.15 | -0.13 | -0.19 | -0.14 | -0.14 | -0.06 | -0.05 | -0.03 | 0.04 | 0.09 | 0.08 | 0.03 | -0.00 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 0.32 | 0.14 | -0.30 | -1.45 | 0.32 | 0.14 |
| 2013 | 0.58 | 0.55 | 0.27 | 0.39 | -1.03 | 0.55 | 0.27 |
| 2014 | -0.27 | 1.68 | 1.51 | 0.47 | -1.18 | 1.68 | 1.51 |
| 2015 | -0.04 | -0.28 | -0.53 | -0.01 | -1.39 | -0.28 | -0.53 |
| 2016 | -1.01 | -0.15 | -0.42 | -1.97 | -3.19 | -0.15 | -0.42 |
| 2017 | -0.41 | -0.93 | -1.19 | -0.89 | -2.20 | -0.93 | -1.19 |
| 2018 | 0.68 | -0.69 | -0.95 | 0.76 | -0.60 | -0.69 | -0.95 |
| 2019 | -1.01 | 0.48 | 0.20 | -2.21 | -3.39 | 0.48 | 0.20 |
| 2020 | 0.15 | 1.73 | 1.51 | 1.29 | 0.25 | 1.73 | 1.51 |
| 2021 | -0.31 | 0.28 | 0.05 | 0.17 | -1.06 | 0.28 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -1% of the gross P&L (15% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.12% against 1.62%).
- Against the market: long side 2.82% a year (Sharpe 0.54), short side -1.22% (Sharpe -0.29; positive = its names lagged the market); long share 177%. Raw: long 10.68%, short -9.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.52% | 0.26 | 0.22 |
| mid | 58% | 0.94% | 0.32 | 0.27 |
| high | 10% | 0.17% | 0.08 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.559% | 34.4% | 887 |
| INHX@2004-06-04 |  | -0.294% | -18.1% | 40 |
| MNK@2013-07-01 | MNK | 0.276% | 17.0% | 107 |
| ENPH@2012-03-30 | ENPH | 0.273% | 16.8% | 691 |
| NLNK@2011-11-11 | NLNK | 0.202% | 12.4% | 585 |
| OSTK@2004-01-02 | OSTK | 0.199% | 12.3% | 1890 |
| CARA@2014-01-31 | CARA | 0.151% | 9.3% | 454 |
| PLT@2004-01-02 | POLY | -0.151% | -9.3% | 664 |
| ACOR@2006-02-10 | ACOR | -0.146% | -9.0% | 1647 |
| AVII@2004-01-02 | SRPT | 0.140% | 8.6% | 1776 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01495 | 281.1% | 4.2018% | 25.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01862 | 199.7% | 3.7185% | 22.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.01940 | 140.1% | -2.7184% | -16.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00484 | 230.9% | 1.1183% | 6.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01158 | 86.9% | 1.0063% | 6.2% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | 0.01628 | 52.6% | 0.8567% | 5.3% |  |
| 2019-12-16 | WVE@2015-11-11 | WVE | 0.01514 | -55.3% | -0.8380% | -5.2% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01329 | 61.6% | 0.8190% | 5.1% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.01274 | -64.0% | -0.8152% | -5.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00461 | 170.8% | 0.7869% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: -30% of the gross P&L (13% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -1.11% against -0.81%).
- Against the market: long side 1.86% a year (Sharpe 0.40), short side -2.68% (Sharpe -0.60; positive = its names lagged the market); long share -228%. Raw: long 9.71%, short -10.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | 0.10% | 0.06 | 0.20 |
| mid | -4% | 0.04% | 0.02 | 0.27 |
| high | 117% | -0.95% | -0.48 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.287% | -35.3% | 1742 |
| INHX@2004-06-04 |  | -0.200% | 24.6% | 40 |
| WFT@2004-01-02 | WFT | -0.164% | 20.2% | 609 |
| XLRN@2013-09-19 |  | 0.160% | -19.8% | 1741 |
| RARX@2016-10-26 |  | -0.143% | 17.6% | 274 |
| AVII@2004-01-02 | SRPT | 0.136% | -16.8% | 1552 |
| ARRY@2004-01-02 |  | 0.135% | -16.6% | 1023 |
| NTAP@2004-01-02 | NTAP | 0.121% | -14.9% | 2517 |
| ANAC@2010-11-24 |  | -0.120% | 14.8% | 568 |
| XNCR@2013-12-03 | XNCR | -0.119% | 14.7% | 1219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.01341 | 140.1% | -1.8790% | 23.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00609 | 230.9% | 1.4063% | -17.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00649 | 199.7% | 1.2958% | -16.0% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.01013 | 101.1% | -1.0238% | 12.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00418 | 193.5% | 0.8092% | -10.0% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.01306 | 57.2% | 0.7469% | -9.2% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | -0.01847 | -39.7% | 0.7327% | -9.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00733 | 97.6% | 0.7155% | -8.8% |  |
| 2020-01-28 | XLRN@2013-09-19 | XLRN | 0.01306 | 50.2% | 0.6553% | -8.1% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00818 | 78.7% | -0.6439% | 7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.12 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **58,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
