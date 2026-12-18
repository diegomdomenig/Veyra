# r2_al62_tech_peer_momentum__xind_xownb

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, peers outside own 2-digit SIC, residual on the company's own summed return over lags 1, 2-5, 6-21 and 22-63.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.61 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.51 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 14% / 49% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.49% / -0.87% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.63 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.19 | 0.13 |
| residual Sharpe after momentum and reversal | 0.61 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.48 |
| rank IC x 100 | 0.05 | 0.01 |
| IC t-stat | 0.48 | 0.08 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.41 |
| Sharpe, gross, best-net half-life | 0.65 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.61** | 0.13 | -0.02 | 0.06 |
| unsmoothed (h0) | 0.19 | 0.22 | 0.04 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | 0.13 | -0.05 | 0.02 | 0.01 | 0.25 | 0.02 | 0.14 | 0.01 | -0.12 | -0.12 | -0.14 | -0.13 | 0.10 | 0.08 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.83 | 0.19 | -4.00% | 4.16% | 33.0% |
| 2 | -0.99 | -0.01 | -2.15% | 1.87% | 14.9% |
| 5 | -0.61 | 0.12 | -1.33% | 1.33% | 10.6% |
| 10 | -0.21 | 0.38 | -0.47% | 1.05% | 8.4% |
| 20 | 0.09 | 0.57 | 0.21% | 0.83% | 6.6% |
| 40 | 0.29 | 0.66 | 0.69% | 0.67% | 5.3% |
| 60 | 0.31 | 0.65 | 0.79% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.02 | -0.02 | 0.00 | -0.07 | -0.08 | -0.08 | -0.05 | -0.01 | -0.02 | -0.01 | 0.03 | 0.10 | 0.18 | 0.13 | 0.17 | 0.22 | 0.24 | 0.27 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.51 | 0.17 | -0.29 | -2.39 | 0.59 | 0.30 |
| 2013 | 0.58 | 2.00 | 1.58 | 2.41 | 0.01 | 1.90 | 1.52 |
| 2014 | 0.33 | 0.75 | 0.42 | 1.41 | -0.47 | 0.58 | 0.30 |
| 2015 | -0.25 | 0.90 | 0.55 | -1.05 | -3.21 | 1.17 | 0.85 |
| 2016 | -0.54 | -0.63 | -1.03 | -1.46 | -3.35 | -1.04 | -1.41 |
| 2017 | 0.11 | 0.09 | -0.34 | 0.35 | -1.89 | 0.28 | -0.10 |
| 2018 | 0.29 | 1.19 | 0.81 | 0.54 | -1.54 | 1.13 | 0.80 |
| 2019 | 0.20 | 1.13 | 0.69 | 0.71 | -1.30 | 1.04 | 0.64 |
| 2020 | -0.09 | 0.50 | 0.15 | 0.30 | -1.34 | 0.38 | 0.06 |
| 2021 | -0.07 | 0.48 | 0.06 | -0.74 | -2.87 | 0.73 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: 51% of the gross P&L (14% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.13% against 1.61%).
- Against the market: long side 2.39% a year (Sharpe 0.86), short side -0.79% (Sharpe -0.35; positive = its names lagged the market); long share 150%. Raw: long 10.26%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.79% | 0.64 | 0.26 |
| mid | 13% | 0.20% | 0.13 | 0.30 |
| high | 39% | 0.62% | 0.51 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.159% | 9.9% | 2328 |
| PBYI@2012-10-19 | PBYI | 0.148% | 9.2% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.090% | 5.6% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.082% | 5.1% | 2517 |
| DBD@2004-01-02 | DBD | 0.078% | 4.8% | 1932 |
| AMAT@2004-01-02 | AMAT | 0.076% | 4.8% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.076% | 4.8% | 1424 |
| SAGE@2014-07-18 | SAGE | 0.074% | 4.6% | 1090 |
| GPRO@2014-06-26 | GPRO | 0.072% | 4.5% | 1244 |
| RNG@2013-09-27 | RNG | -0.071% | -4.4% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00586 | 295.4% | 1.7320% | 10.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00796 | 199.7% | 1.5901% | 9.9% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01231 | -48.4% | -0.5963% | -3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00241 | 230.9% | 0.5562% | 3.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00673 | 70.0% | 0.4717% | 2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00345 | 130.4% | -0.4495% | -2.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00148 | 281.1% | 0.4160% | 2.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00422 | 87.7% | -0.3702% | -2.3% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | 0.00952 | 34.5% | 0.3279% | 2.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00376 | 86.9% | 0.3268% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 94% of the gross P&L (12% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.22% against 0.41%).
- Against the market: long side 1.83% a year (Sharpe 0.71), short side -1.41% (Sharpe -0.59; positive = its names lagged the market); long share 438%. Raw: long 9.71%, short -9.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | 0.51% | 0.45 | 0.25 |
| mid | -0% | -0.00% | -0.00 | 0.30 |
| high | -25% | -0.10% | -0.09 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.183% | 44.8% | 1911 |
| SGMS@2004-01-02 | SGMS | -0.122% | -29.7% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.121% | 29.5% | 2517 |
| SABR@2014-04-17 | SABR | -0.082% | -20.0% | 1050 |
| WATT@2014-03-28 | WATT | 0.072% | 17.6% | 648 |
| AVII@2004-01-02 | SRPT | 0.070% | 17.1% | 2327 |
| GTI@2004-01-02 |  | 0.070% | 17.0% | 703 |
| ARWR@2004-09-03 | ARWR | 0.068% | 16.6% | 1326 |
| QDEL@2004-01-02 | QDEL | -0.065% | -15.9% | 2495 |
| MAKO@2008-02-14 |  | -0.065% | -15.8% | 495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00431 | 295.4% | 1.2734% | 31.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00350 | 199.7% | 0.6982% | 17.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00217 | 281.1% | 0.6105% | 14.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00332 | 168.1% | 0.5580% | 13.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00388 | 120.1% | 0.4655% | 11.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00447 | 92.8% | -0.4144% | -10.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00554 | 70.0% | 0.3882% | 9.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00308 | 112.2% | -0.3451% | -8.4% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00607 | 51.9% | -0.3149% | -7.7% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00655 | -48.0% | -0.3145% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.05 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **55,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
