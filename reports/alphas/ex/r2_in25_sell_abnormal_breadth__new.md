# r2_in25_sell_abnormal_breadth__new

IN25: more, or fewer, sellers than this firm usually has at this time of year. NS = distinct officers and directors (people) with a discretionary sale owner-day of at least $10,000 (XS21's EV_SELL: code S, no 10b5-1 flag, not exercise- or withholding-linked, priced within 20% of the close) known in the last W sessions; b = SEAS(NS), the mean NS of the same windows ending 252, 504 and 756 sessions before that the issuer's Form 4 history covers (at least two); the new-seller leg: -NS where b = 0 (selling that is new for the season), else 0; W = 63 sessions.

Family IN, catalogue idea IN25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -113% / 24% / -19% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.63 |
| residual Sharpe after momentum and reversal | 0.78 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.65 |
| rank IC x 100 | -0.02 | 0.08 |
| IC t-stat | -0.13 | 0.70 |
| P&L t-stat, gross, unsmoothed | 1.83 | 2.11 |
| Sharpe, gross, best-net half-life | 0.50 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.15 |
| best-net half-life | 5 | 5 |
| style R² | 0.23 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.78** | -0.17 | 0.02 | 0.19 |
| unsmoothed (h0) | 0.56 | 0.78 | -0.17 | 0.02 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | -0.12 | 0.01 | 0.06 | -0.06 | -0.43 | -0.10 | -0.08 | -0.12 | 0.13 | 0.14 | 0.14 | 0.09 | -0.14 | 0.23 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.56 | -0.28% | 1.04% | 8.3% |
| 2 | -0.01 | 0.53 | -0.01% | 0.73% | 5.8% |
| 5 | 0.04 | 0.50 | 0.07% | 0.60% | 4.8% |
| 10 | 0.03 | 0.45 | 0.06% | 0.51% | 4.1% |
| 20 | 0.02 | 0.41 | 0.03% | 0.43% | 3.4% |
| 40 | -0.04 | 0.33 | -0.06% | 0.37% | 2.9% |
| 60 | -0.06 | 0.29 | -0.10% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.03 | 0.06 | 0.06 | 0.07 | 0.03 | -0.01 | -0.03 | -0.02 | -0.04 | -0.05 | -0.03 | 0.01 | -0.03 | -0.00 | 0.00 | -0.05 | -0.04 | -0.04 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.50 | 0.44 | -0.40 | 0.44 | -0.40 | 0.07 | -0.48 |
| 2013 | 0.57 | 1.00 | -0.15 | 1.00 | -0.15 | 1.28 | 0.53 |
| 2014 | -0.32 | 0.86 | -0.18 | 0.86 | -0.18 | 0.61 | -0.05 |
| 2015 | 0.72 | 0.05 | -0.66 | 0.05 | -0.66 | -0.05 | -0.52 |
| 2016 | 0.26 | 0.95 | 0.17 | 0.95 | 0.17 | 1.63 | 1.11 |
| 2017 | -0.20 | 0.97 | 0.21 | 0.97 | 0.21 | 1.05 | 0.56 |
| 2018 | -0.59 | 0.60 | -0.14 | 0.60 | -0.14 | 0.45 | -0.05 |
| 2019 | -0.28 | 2.13 | 1.37 | 2.13 | 1.37 | 1.85 | 1.37 |
| 2020 | 1.08 | 0.20 | -0.27 | 0.20 | -0.27 | -0.05 | -0.35 |
| 2021 | -0.95 | -0.66 | -1.27 | -0.66 | -1.27 | -0.68 | -1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: -113% of the gross P&L (24% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.00% against 1.02%).
- Against the market: long side 0.06% a year (Sharpe 0.07), short side 0.96% (Sharpe 0.46; positive = its names lagged the market); long share 6%. Raw: long 7.93%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 1.17% | 1.00 | 0.34 |
| mid | 26% | 0.26% | 0.22 | 0.33 |
| high | -41% | -0.41% | -0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | -0.123% | -12.1% | 1048 |
| GME@2004-01-02 | GME | -0.118% | -11.6% | 2285 |
| HZNP@2011-07-28 | HZNP | -0.108% | -10.6% | 1993 |
| FLGT@2016-09-29 | FLGT | -0.088% | -8.7% | 442 |
| CDIS@2004-01-02 | HLX | 0.065% | 6.4% | 1968 |
| NCLH@2013-01-18 | NCLH | 0.065% | 6.4% | 1688 |
| SPWH@2014-04-17 | SPWH | -0.061% | -6.0% | 464 |
| UNT@2004-01-02 | UNT | 0.059% | 5.8% | 1929 |
| WHR@2004-01-02 | WHR | 0.059% | 5.8% | 2517 |
| PTEN@2004-01-02 | PTEN | 0.058% | 5.7% | 2096 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00260 | 199.7% | -0.5190% | -5.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00306 | 134.8% | -0.4126% | -4.1% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00438 | 86.9% | -0.3808% | -3.8% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00525 | -71.0% | 0.3725% | 3.7% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00451 | -78.8% | 0.3551% | 3.5% |  |
| 2020-03-19 | PFGC@2015-10-01 | PFGC | -0.00567 | 59.1% | -0.3353% | -3.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00411 | -75.5% | 0.3100% | 3.1% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00485 | 61.9% | -0.2998% | -3.0% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00288 | 103.9% | -0.2996% | -3.0% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00505 | 59.0% | -0.2977% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.10 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **52,782**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
