# r2_al62_tech_peer_momentum__l126_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 126, all peers, residual on the company's own summed return over the same 126 sessions.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.50 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.59 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 12% / 56% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.88 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / -0.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.33 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.47 | 0.27 |
| residual Sharpe after momentum and reversal | 0.50 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.34 |
| rank IC x 100 | 0.10 | -0.00 |
| IC t-stat | 0.88 | -0.04 |
| P&L t-stat, gross, unsmoothed | 1.55 | 0.87 |
| Sharpe, gross, best-net half-life | 0.55 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.08 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.55 | **0.50** | 0.13 | -0.02 | 0.07 |
| unsmoothed (h0) | 0.47 | 0.42 | 0.11 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.19 | -0.05 | 0.03 | 0.03 | 0.25 | 0.03 | 0.13 | -0.03 | -0.15 | -0.16 | -0.23 | -0.19 | 0.17 | 0.12 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.47 | -0.79% | 1.66% | 13.1% |
| 2 | 0.03 | 0.47 | 0.07% | 0.79% | 6.3% |
| 5 | 0.15 | 0.50 | 0.36% | 0.57% | 4.5% |
| 10 | 0.24 | 0.55 | 0.56% | 0.47% | 3.7% |
| 20 | 0.27 | 0.55 | 0.64% | 0.40% | 3.2% |
| 40 | 0.23 | 0.48 | 0.54% | 0.36% | 2.8% |
| 60 | 0.18 | 0.42 | 0.43% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.10 | 0.12 | 0.13 | 0.09 | 0.12 | 0.15 | 0.18 | 0.20 | 0.16 | 0.15 | 0.16 | 0.16 | 0.16 | 0.17 | 0.16 | 0.17 | 0.16 | 0.18 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.08 | -0.23 | 0.02 | -0.96 | 0.08 | -0.23 |
| 2013 | 0.22 | 1.64 | 1.34 | 1.44 | 0.52 | 1.64 | 1.34 |
| 2014 | 0.07 | 0.32 | 0.02 | 0.96 | 0.11 | 0.32 | 0.02 |
| 2015 | 0.55 | 1.15 | 0.93 | 1.16 | 0.47 | 1.15 | 0.93 |
| 2016 | -0.25 | -0.03 | -0.36 | -0.72 | -1.63 | -0.03 | -0.36 |
| 2017 | -0.19 | -0.20 | -0.49 | -0.91 | -1.87 | -0.20 | -0.49 |
| 2018 | 0.60 | 1.03 | 0.77 | 0.99 | 0.23 | 1.03 | 0.77 |
| 2019 | -0.21 | 0.19 | -0.12 | 0.00 | -0.94 | 0.19 | -0.12 |
| 2020 | 0.11 | 0.33 | 0.08 | 0.96 | 0.42 | 0.33 | 0.08 |
| 2021 | 0.02 | 0.92 | 0.65 | 0.48 | -0.29 | 0.92 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.55

- Top 1% of name-days: 86% of the gross P&L (12% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.31% against 1.29%).
- Against the market: long side 2.16% a year (Sharpe 0.74), short side -0.90% (Sharpe -0.38; positive = its names lagged the market); long share 172%. Raw: long 10.04%, short -8.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 1.15% | 0.91 | 0.25 |
| mid | -36% | -0.47% | -0.36 | 0.31 |
| high | 47% | 0.61% | 0.50 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.144% | 11.2% | 2434 |
| TROX@2012-06-18 | TROX | 0.134% | 10.4% | 1342 |
| QDEL@2004-01-02 | QDEL | -0.094% | -7.3% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.090% | 7.0% | 2331 |
| AVAV@2007-01-23 | AVAV | 0.081% | 6.3% | 2517 |
| SSYS@2004-01-02 | SSYS | 0.080% | 6.2% | 2517 |
| LRCX@2004-01-02 | LRCX | 0.074% | 5.7% | 2517 |
| WATT@2014-03-28 | WATT | 0.072% | 5.6% | 669 |
| ASTE@2004-01-02 | ASTE | 0.072% | 5.6% | 2517 |
| BRKS@2004-01-02 | AZTA | 0.070% | 5.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00616 | 199.7% | -1.2300% | -9.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00367 | 168.1% | 0.6174% | 4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00200 | 230.9% | 0.4613% | 3.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00370 | 119.6% | -0.4431% | -3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00306 | 145.0% | -0.4429% | -3.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00313 | 140.1% | -0.4391% | -3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00196 | 193.5% | 0.3796% | 2.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00335 | 95.1% | -0.3184% | -2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00318 | 98.0% | 0.3112% | 2.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00315 | 97.6% | 0.3076% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 86% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.16% against 1.12%).
- Against the market: long side 2.09% a year (Sharpe 0.72), short side -1.00% (Sharpe -0.41; positive = its names lagged the market); long share 191%. Raw: long 9.97%, short -8.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.73% | 0.59 | 0.25 |
| mid | -25% | -0.28% | -0.21 | 0.30 |
| high | 60% | 0.67% | 0.55 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.128% | 11.5% | 2434 |
| TROX@2012-06-18 | TROX | 0.110% | 9.8% | 1342 |
| AVAV@2007-01-23 | AVAV | 0.100% | 9.0% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.093% | 8.4% | 1911 |
| AVII@2004-01-02 | SRPT | -0.093% | -8.3% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.092% | 8.2% | 2014 |
| QDEL@2004-01-02 | QDEL | -0.087% | -7.8% | 2495 |
| SPWRA@2008-09-30 | SPWR | 0.081% | 7.2% | 2331 |
| WATT@2014-03-28 | WATT | 0.060% | 5.3% | 669 |
| DVAX@2004-02-19 | DVAX | -0.059% | -5.3% | 1029 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00607 | 199.7% | -1.2118% | -10.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00265 | 295.4% | 0.7837% | 7.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00328 | 168.1% | 0.5518% | 5.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00354 | 119.6% | -0.4230% | -3.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00178 | 230.9% | 0.4117% | 3.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00250 | 140.1% | -0.3503% | -3.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00309 | 95.1% | -0.2936% | -2.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00149 | 193.5% | 0.2877% | 2.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00318 | 88.3% | -0.2807% | -2.5% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00330 | 84.4% | 0.2787% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.08 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **55,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
