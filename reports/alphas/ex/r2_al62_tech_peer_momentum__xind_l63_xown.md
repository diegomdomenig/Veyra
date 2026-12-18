# r2_al62_tech_peer_momentum__xind_l63_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 63, peers outside own 2-digit SIC, residual on the company's own summed return over the same 63 sessions.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.44 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.54 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 13% / 46% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.35% / -1.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.44 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.39 | 0.32 |
| residual Sharpe after momentum and reversal | 0.44 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.48 |
| rank IC x 100 | 0.16 | 0.12 |
| IC t-stat | 1.53 | 1.07 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.03 |
| Sharpe, gross, best-net half-life | 0.49 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.17 |
| best-net half-life | 40 | 40 |
| style R² | 0.09 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.49 | **0.44** | 0.12 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.39 | 0.38 | 0.09 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.16 | -0.06 | 0.02 | 0.02 | 0.24 | 0.02 | 0.17 | -0.01 | -0.14 | -0.13 | -0.18 | -0.15 | 0.13 | 0.09 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.39 | -1.76% | 2.37% | 18.8% |
| 2 | -0.27 | 0.33 | -0.60% | 1.08% | 8.6% |
| 5 | -0.08 | 0.38 | -0.18% | 0.76% | 6.0% |
| 10 | 0.03 | 0.41 | 0.06% | 0.61% | 4.8% |
| 20 | 0.10 | 0.43 | 0.22% | 0.51% | 4.0% |
| 40 | 0.20 | 0.49 | 0.46% | 0.44% | 3.5% |
| 60 | 0.18 | 0.45 | 0.43% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.15 | 0.15 | 0.13 | 0.11 | 0.11 | 0.13 | 0.12 | 0.13 | 0.17 | 0.17 | 0.18 | 0.18 | 0.19 | 0.18 | 0.17 | 0.18 | 0.18 | 0.20 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.76 | 0.41 | -0.39 | -1.78 | 0.76 | 0.41 |
| 2013 | 0.60 | 0.88 | 0.56 | 2.33 | 1.10 | 0.88 | 0.56 |
| 2014 | 0.38 | 0.49 | 0.22 | 0.90 | -0.37 | 0.49 | 0.22 |
| 2015 | 0.32 | 1.53 | 1.28 | 0.58 | -0.53 | 1.53 | 1.28 |
| 2016 | -0.36 | -0.29 | -0.61 | -0.51 | -1.73 | -0.29 | -0.61 |
| 2017 | -0.31 | -0.42 | -0.73 | -0.79 | -2.13 | -0.42 | -0.73 |
| 2018 | 0.59 | 1.30 | 1.01 | 1.19 | 0.09 | 1.30 | 1.01 |
| 2019 | 0.35 | -0.00 | -0.34 | 1.21 | -0.01 | -0.00 | -0.34 |
| 2020 | 0.09 | -0.05 | -0.32 | 0.29 | -0.63 | -0.05 | -0.32 |
| 2021 | -0.13 | 0.62 | 0.33 | -0.73 | -2.05 | 0.62 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.49

- Top 1% of name-days: 35% of the gross P&L (13% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.18% against 1.14%).
- Against the market: long side 2.35% a year (Sharpe 0.86), short side -1.22% (Sharpe -0.54; positive = its names lagged the market); long share 208%. Raw: long 10.22%, short -9.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.79% | 0.67 | 0.25 |
| mid | -36% | -0.41% | -0.29 | 0.30 |
| high | 67% | 0.77% | 0.63 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.110% | 9.6% | 2434 |
| ZGNX@2010-11-23 | ZGNX | 0.102% | 9.0% | 1424 |
| PBYI@2012-10-19 | PBYI | 0.098% | 8.5% | 1911 |
| ONCE@2015-01-30 | ONCE | -0.096% | -8.4% | 184 |
| PAMT@2012-03-22 | HEAR | -0.092% | -8.0% | 647 |
| ASTE@2004-01-02 | ASTE | 0.090% | 7.9% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.083% | 7.2% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.082% | 7.2% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.078% | 6.8% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.076% | 6.6% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00478 | 295.4% | 1.4131% | 12.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00631 | 120.1% | -0.7580% | -6.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00508 | 140.1% | -0.7113% | -6.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00290 | 199.7% | -0.5796% | -5.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00134 | 281.1% | -0.3764% | -3.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00212 | 170.8% | 0.3615% | 3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00150 | 230.9% | 0.3453% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00202 | 168.1% | -0.3394% | -3.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00395 | 83.4% | -0.3297% | -2.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00668 | -48.4% | -0.3238% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 83% of the gross P&L (12% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.84% against 0.86%).
- Against the market: long side 1.89% a year (Sharpe 0.70), short side -1.01% (Sharpe -0.44; positive = its names lagged the market); long share 215%. Raw: long 9.73%, short -8.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 0.75% | 0.65 | 0.25 |
| mid | -27% | -0.23% | -0.19 | 0.30 |
| high | 40% | 0.35% | 0.29 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.106% | 12.3% | 2331 |
| SAGE@2014-07-18 | SAGE | 0.089% | 10.4% | 1090 |
| AVAV@2007-01-23 | AVAV | 0.086% | 10.0% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.085% | -10.0% | 2495 |
| IPGP@2006-12-13 | IPGP | 0.083% | 9.7% | 2517 |
| TDSC@2004-01-02 | DDD | 0.080% | 9.4% | 2434 |
| AVAN@2008-04-07 | CLDX | -0.064% | -7.5% | 837 |
| DBD@2004-01-02 | DBD | 0.063% | 7.4% | 1932 |
| CLB@2004-01-02 | CLB | 0.063% | 7.3% | 2517 |
| SABR@2014-04-17 | SABR | -0.060% | -7.0% | 1050 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00205 | 295.4% | 0.6066% | 7.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00390 | 130.4% | -0.5083% | -5.9% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00636 | 70.0% | 0.4455% | 5.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00291 | 140.1% | -0.4077% | -4.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00450 | 83.4% | -0.3750% | -4.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00161 | 230.9% | 0.3716% | 4.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00115 | 281.1% | -0.3245% | -3.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00175 | 170.8% | 0.2981% | 3.5% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00385 | -74.4% | 0.2865% | 3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00166 | 172.2% | 0.2858% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.11 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **55,316**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
