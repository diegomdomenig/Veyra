# r2_al62_tech_peer_momentum__xind_l63

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 63 sessions, peers outside the company's own 2-digit SIC only.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.45 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.57 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 13% / 43% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.48% / -1.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.39 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.27 | 0.13 |
| residual Sharpe after momentum and reversal | 0.45 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.41 |
| rank IC x 100 | 0.18 | 0.12 |
| IC t-stat | 1.62 | 1.01 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.42 |
| Sharpe, gross, best-net half-life | 0.52 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.53 | **0.45** | 0.20 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.27 | 0.28 | 0.14 | -0.08 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | 0.19 | -0.05 | 0.01 | 0.02 | 0.38 | 0.02 | 0.22 | 0.04 | -0.19 | -0.20 | -0.22 | -0.21 | 0.16 | 0.19 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.27 | -1.97% | 2.36% | 18.8% |
| 2 | -0.32 | 0.24 | -0.75% | 1.08% | 8.5% |
| 5 | -0.12 | 0.31 | -0.28% | 0.76% | 6.0% |
| 10 | 0.01 | 0.37 | 0.04% | 0.61% | 4.8% |
| 20 | 0.13 | 0.44 | 0.31% | 0.51% | 4.0% |
| 40 | 0.26 | 0.53 | 0.64% | 0.44% | 3.5% |
| 60 | 0.26 | 0.52 | 0.67% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.16 | 0.16 | 0.15 | 0.14 | 0.15 | 0.15 | 0.15 | 0.19 | 0.19 | 0.21 | 0.22 | 0.24 | 0.23 | 0.21 | 0.21 | 0.21 | 0.23 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.67 | 0.34 | -0.65 | -1.97 | 0.72 | 0.41 |
| 2013 | 0.62 | 1.14 | 0.85 | 2.33 | 1.20 | 1.13 | 0.86 |
| 2014 | 0.46 | 0.53 | 0.27 | 1.02 | -0.19 | 0.38 | 0.14 |
| 2015 | 0.43 | 1.46 | 1.23 | 0.63 | -0.41 | 1.63 | 1.42 |
| 2016 | -0.42 | -0.52 | -0.83 | -0.70 | -1.86 | -0.91 | -1.20 |
| 2017 | -0.32 | -0.41 | -0.71 | -1.00 | -2.31 | -0.16 | -0.44 |
| 2018 | 0.69 | 1.27 | 0.99 | 1.13 | 0.06 | 1.17 | 0.91 |
| 2019 | 0.39 | -0.03 | -0.35 | 1.26 | 0.05 | -0.24 | -0.53 |
| 2020 | 0.08 | -0.00 | -0.23 | -0.09 | -0.85 | 0.01 | -0.22 |
| 2021 | -0.09 | 1.07 | 0.79 | -0.84 | -2.10 | 1.22 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.53

- Top 1% of name-days: 22% of the gross P&L (13% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.33% against 1.33%).
- Against the market: long side 2.47% a year (Sharpe 0.88), short side -1.15% (Sharpe -0.52; positive = its names lagged the market); long share 187%. Raw: long 10.33%, short -9.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 0.73% | 0.62 | 0.25 |
| mid | -26% | -0.34% | -0.24 | 0.30 |
| high | 71% | 0.94% | 0.74 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.109% | 8.3% | 2331 |
| TDSC@2004-01-02 | DDD | 0.108% | 8.1% | 2434 |
| ZGNX@2010-11-23 | ZGNX | 0.105% | 7.9% | 1424 |
| TSLA@2010-06-29 | TSLA | 0.103% | 7.8% | 2517 |
| ONCE@2015-01-30 | ONCE | -0.097% | -7.3% | 184 |
| ASTE@2004-01-02 | ASTE | 0.092% | 6.9% | 2517 |
| PAMT@2012-03-22 | HEAR | -0.091% | -6.9% | 647 |
| PBYI@2012-10-19 | PBYI | 0.085% | 6.4% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.080% | 6.1% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.078% | 5.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00466 | 295.4% | 1.3772% | 10.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00548 | 199.7% | -1.0954% | -8.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00622 | 120.1% | -0.7474% | -5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00138 | 281.1% | -0.3885% | -2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00224 | 168.1% | -0.3768% | -2.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 230.9% | 0.3350% | 2.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00514 | -62.9% | -0.3234% | -2.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00380 | 83.4% | -0.3169% | -2.4% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00652 | -48.4% | -0.3158% | -2.4% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00359 | 86.9% | 0.3120% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.61% against 0.64%).
- Against the market: long side 1.82% a year (Sharpe 0.66), short side -1.16% (Sharpe -0.51; positive = its names lagged the market); long share 274%. Raw: long 9.67%, short -9.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 0.63% | 0.55 | 0.25 |
| mid | -44% | -0.28% | -0.22 | 0.30 |
| high | 45% | 0.29% | 0.23 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.126% | 19.7% | 2331 |
| SAGE@2014-07-18 | SAGE | 0.086% | 13.4% | 1090 |
| TDSC@2004-01-02 | DDD | 0.086% | 13.4% | 2434 |
| AVAV@2007-01-23 | AVAV | 0.082% | 12.8% | 2517 |
| IPGP@2006-12-13 | IPGP | 0.081% | 12.7% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.081% | -12.6% | 2495 |
| SABR@2014-04-17 | SABR | -0.075% | -11.7% | 1050 |
| GT@2004-01-02 | GT | -0.061% | -9.6% | 2394 |
| AVAN@2008-04-07 | CLDX | -0.060% | -9.4% | 837 |
| CLB@2004-01-02 | CLB | 0.060% | 9.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00206 | 295.4% | 0.6088% | 9.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00399 | 130.4% | -0.5197% | -8.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00242 | 199.7% | -0.4839% | -7.6% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00637 | 70.0% | 0.4463% | 7.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00192 | 230.9% | 0.4439% | 6.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00425 | 83.4% | -0.3545% | -5.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00119 | 281.1% | -0.3343% | -5.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00164 | 172.2% | 0.2820% | 4.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00188 | 145.0% | -0.2728% | -4.3% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00345 | -74.4% | 0.2567% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.12 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **53,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
