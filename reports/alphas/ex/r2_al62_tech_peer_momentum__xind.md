# r2_al62_tech_peer_momentum__xind

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21 sessions, peers outside the company's own 2-digit SIC only (the pure technology link).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 14% / 39% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.23% / -0.82% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.43 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.02 | -0.06 |
| residual Sharpe after momentum and reversal | 0.47 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.38 |
| rank IC x 100 | 0.01 | -0.03 |
| IC t-stat | 0.13 | -0.22 |
| P&L t-stat, gross, unsmoothed | -0.07 | -0.22 |
| Sharpe, gross, best-net half-life | 0.55 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.47** | 0.21 | -0.03 | 0.14 |
| unsmoothed (h0) | -0.02 | 0.12 | 0.04 | -0.13 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.13 | -0.04 | 0.02 | -0.01 | 0.36 | 0.04 | 0.16 | 0.07 | -0.16 | -0.16 | -0.17 | -0.16 | 0.13 | 0.15 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | -0.02 | -4.24% | 3.95% | 31.3% |
| 2 | -1.06 | -0.17 | -2.49% | 1.83% | 14.5% |
| 5 | -0.75 | -0.08 | -1.76% | 1.32% | 10.5% |
| 10 | -0.40 | 0.15 | -0.93% | 1.04% | 8.3% |
| 20 | -0.06 | 0.38 | -0.16% | 0.82% | 6.5% |
| 40 | 0.16 | 0.53 | 0.41% | 0.66% | 5.2% |
| 60 | 0.22 | 0.55 | 0.57% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.03 | -0.03 | -0.02 | -0.08 | -0.08 | -0.08 | -0.07 | -0.05 | -0.08 | -0.05 | 0.01 | 0.10 | 0.20 | 0.13 | 0.13 | 0.19 | 0.21 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.18 | -0.59 | -0.52 | -2.56 | -0.18 | -0.59 |
| 2013 | 0.51 | 2.10 | 1.73 | 2.35 | 0.08 | 2.10 | 1.73 |
| 2014 | 0.31 | 0.78 | 0.50 | 1.37 | -0.32 | 0.78 | 0.50 |
| 2015 | -0.21 | 0.97 | 0.70 | -0.97 | -2.79 | 0.97 | 0.70 |
| 2016 | -0.66 | -1.06 | -1.41 | -1.62 | -3.29 | -1.06 | -1.41 |
| 2017 | 0.11 | 0.03 | -0.34 | 0.19 | -1.82 | 0.03 | -0.34 |
| 2018 | 0.42 | 1.04 | 0.74 | 0.67 | -1.24 | 1.04 | 0.74 |
| 2019 | 0.15 | 0.99 | 0.61 | 0.64 | -1.22 | 0.99 | 0.61 |
| 2020 | -0.31 | 0.23 | -0.05 | -0.56 | -1.87 | 0.23 | -0.05 |
| 2021 | -0.12 | 0.69 | 0.36 | -0.87 | -2.72 | 0.69 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: 22% of the gross P&L (14% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.17% against 1.41%).
- Against the market: long side 2.23% a year (Sharpe 0.78), short side -0.82% (Sharpe -0.37; positive = its names lagged the market); long share 159%. Raw: long 10.09%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.70% | 0.55 | 0.26 |
| mid | -15% | -0.21% | -0.13 | 0.30 |
| high | 65% | 0.92% | 0.71 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.132% | 9.4% | 1911 |
| TDSC@2004-01-02 | DDD | 0.093% | 6.6% | 2434 |
| ASTE@2004-01-02 | ASTE | 0.086% | 6.1% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.084% | 5.9% | 1244 |
| TSLA@2010-06-29 | TSLA | 0.083% | 5.9% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.081% | 5.7% | 2517 |
| AMAT@2004-01-02 | AMAT | 0.081% | 5.7% | 2517 |
| RNG@2013-09-27 | RNG | -0.081% | -5.7% | 1616 |
| TASR@2004-01-02 | AXON | -0.080% | -5.7% | 1868 |
| SPWRA@2008-09-30 | SPWR | 0.079% | 5.6% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00650 | 295.4% | 1.9196% | 13.6% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01436 | -48.4% | -0.6957% | -4.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00682 | 68.6% | 0.4683% | 3.3% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00665 | 70.0% | 0.4658% | 3.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00505 | 86.9% | 0.4388% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00172 | 230.9% | 0.3982% | 2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00331 | 120.1% | -0.3976% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00304 | 130.4% | -0.3971% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00269 | 145.0% | -0.3905% | -2.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00608 | -62.9% | -0.3828% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.02

- Top 1% of name-days: -347% of the gross P&L (12% of the absolute contributions); top 10 names: -832%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.17% against -0.05%).
- Against the market: long side 1.58% a year (Sharpe 0.61), short side -1.60% (Sharpe -0.67; positive = its names lagged the market); long share -10443%. Raw: long 9.43%, short -9.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -868% | 0.41% | 0.35 | 0.25 |
| mid | 358% | -0.17% | -0.13 | 0.30 |
| high | 609% | -0.29% | -0.23 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.200% | -426.3% | 1911 |
| SGMS@2004-01-02 | SGMS | -0.124% | 263.7% | 2517 |
| AVAV@2007-01-23 | AVAV | 0.122% | -260.6% | 2517 |
| SABR@2014-04-17 | SABR | -0.086% | 184.3% | 1050 |
| GTI@2004-01-02 |  | 0.073% | -155.7% | 712 |
| ICPT@2012-10-11 | ICPT | 0.072% | -153.4% | 2014 |
| QDEL@2004-01-02 | QDEL | -0.070% | 149.6% | 2495 |
| ARWR@2004-09-03 | ARWR | 0.069% | -147.5% | 1326 |
| TDSC@2004-01-02 | DDD | 0.069% | -147.4% | 2434 |
| ZAGG@2009-11-10 | ZAGG | 0.065% | -138.4% | 856 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00472 | 295.4% | 1.3952% | -297.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00334 | 168.1% | 0.5613% | -119.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00173 | 281.1% | 0.4851% | -103.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00389 | 120.1% | 0.4675% | -99.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00447 | 92.8% | -0.4146% | 88.4% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00572 | 70.0% | 0.4006% | -85.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00148 | 230.9% | 0.3415% | -72.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00301 | 112.2% | -0.3373% | 71.9% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00672 | -48.0% | -0.3224% | 68.8% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00618 | 51.9% | -0.3203% | 68.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.06 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **53,482**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
