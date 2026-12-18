# r2_al62_tech_peer_momentum__ctrl_rnd_l2_1530_xown

AL62 placebo: as ``__l2_1530_xown`` with each company's peers drawn at random from E_pat (same number and weights), redrawn monthly.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.07 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 15% / 43% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -2.74 |
| annual return, net of 5 bps | -2.23% |
| daily turnover | 14.3% |
| cost-model cost a year | 6.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.95% / -2.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.06 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.10 | -0.08 |
| residual Sharpe after momentum and reversal | -0.08 | -0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.14 |
| rank IC x 100 | 0.04 | 0.04 |
| IC t-stat | 0.47 | 0.54 |
| P&L t-stat, gross, unsmoothed | -0.32 | -0.27 |
| Sharpe, gross, best-net half-life | -0.08 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.92 | -0.89 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.08 | **-0.08** | -0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.10 | -0.14 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | -0.03 | 0.02 | 0.04 | -0.00 | -0.01 | 0.01 | 0.03 | -0.01 | -0.00 | -0.02 | 0.03 | -0.03 | 0.01 | 0.01 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.57 | -0.10 | -12.48% | 12.06% | 95.7% |
| 2 | -4.60 | -0.19 | -7.79% | 7.22% | 57.3% |
| 5 | -3.11 | -0.18 | -5.56% | 4.99% | 39.6% |
| 10 | -2.23 | -0.15 | -4.21% | 3.69% | 29.2% |
| 20 | -1.57 | -0.10 | -3.18% | 2.73% | 21.6% |
| 40 | -1.14 | -0.11 | -2.56% | 2.07% | 16.4% |
| 60 | -0.92 | -0.08 | -2.23% | 1.80% | 14.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | -0.05 | 0.02 | 0.05 | 0.01 | -0.01 | -0.13 | -0.07 | 0.08 | 0.09 | -0.04 | -0.02 | 0.02 | -0.06 | -0.09 | 0.03 | 0.10 | 0.09 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.37 | -0.29 | 0.83 | -6.95 | 0.37 | -0.29 |
| 2013 | -0.32 | 0.45 | -0.70 | -1.89 | -11.51 | 0.45 | -0.70 |
| 2014 | -0.22 | -0.85 | -1.43 | -0.38 | -8.30 | -0.85 | -1.43 |
| 2015 | 0.20 | -0.49 | -1.50 | 0.13 | -8.40 | -0.49 | -1.50 |
| 2016 | -0.15 | -0.35 | -1.43 | -1.09 | -9.79 | -0.35 | -1.43 |
| 2017 | -0.30 | 0.93 | -0.12 | 0.54 | -7.62 | 0.93 | -0.12 |
| 2018 | 0.31 | 1.56 | 0.50 | 0.36 | -7.25 | 1.56 | 0.50 |
| 2019 | 0.36 | -0.18 | -1.15 | 0.53 | -6.34 | -0.18 | -1.15 |
| 2020 | 0.05 | -0.53 | -1.28 | -0.65 | -5.91 | -0.53 | -1.28 |
| 2021 | -0.11 | -0.84 | -1.72 | 0.34 | -6.74 | -0.84 | -1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.08

- Top 1% of name-days: 92% of the gross P&L (15% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.13% against -0.18%).
- Against the market: long side 1.95% a year (Sharpe 0.71), short side -2.17% (Sharpe -0.76; positive = its names lagged the market); long share -881%. Raw: long 9.83%, short -10.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -432% | 0.79% | 0.59 | 0.26 |
| mid | 463% | -0.85% | -0.44 | 0.30 |
| high | 68% | -0.13% | -0.11 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.340% | 184.4% | 2014 |
| AVII@2004-01-02 | SRPT | 0.135% | -73.6% | 2328 |
| ITCI@2014-01-31 | ITCI | -0.125% | 67.9% | 1595 |
| CGEN@2004-01-02 | CGEN | -0.102% | 55.1% | 421 |
| SEDG@2015-03-26 | SEDG | 0.101% | -54.9% | 1449 |
| BE@2018-07-25 | BE | 0.100% | -54.3% | 547 |
| UBNT@2011-10-14 | UI | 0.081% | -44.0% | 2184 |
| AVAN@2008-04-07 | CLDX | -0.080% | 43.2% | 837 |
| SNCR@2006-06-15 | SNCR | 0.075% | -40.6% | 1342 |
| GERN@2004-01-02 | GERN | 0.074% | -40.1% | 81 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.01129 | 281.1% | -3.1728% | 172.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01208 | 199.7% | 2.4119% | -131.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00406 | 193.5% | -0.7859% | 42.7% |  |
| 2013-02-08 | SNCR@2006-06-15 | SNCR | 0.02618 | 19.6% | 0.5129% | -27.9% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.02384 | -20.0% | -0.4769% | 25.9% |  |
| 2017-08-09 | FOSL@2004-01-02 | FOSL | -0.01810 | -25.1% | 0.4540% | -24.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00305 | 145.0% | 0.4416% | -24.0% |  |
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.01859 | -22.6% | 0.4193% | -22.8% |  |
| 2019-06-03 | MRTX@2013-07-15 | MRTX | 0.01242 | 31.6% | 0.3924% | -21.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00530 | 72.7% | -0.3849% | 20.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 297% of the gross P&L (11% of the absolute contributions); top 10 names: 105%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.07% against -0.17%).
- Against the market: long side 1.24% a year (Sharpe 0.52), short side -1.41% (Sharpe -0.59; positive = its names lagged the market); long share -743%. Raw: long 9.12%, short -9.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -93% | 0.16% | 0.15 | 0.25 |
| mid | 42% | -0.07% | -0.06 | 0.30 |
| high | 151% | -0.25% | -0.27 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.094% | 56.8% | 1595 |
| ACAD@2004-05-27 | ACAD | -0.083% | 49.9% | 2245 |
| HTI@2004-11-01 | HALO | 0.070% | -42.3% | 2517 |
| PACB@2010-10-27 | PACB | -0.069% | 41.7% | 881 |
| IRTC@2016-10-20 | IRTC | 0.065% | -39.3% | 652 |
| GRPN@2011-11-04 | GRPN | -0.065% | 39.2% | 1069 |
| SCSS@2004-01-02 | SNBR | 0.063% | -37.7% | 1953 |
| VRTX@2004-01-02 | VRTX | 0.062% | -37.5% | 2517 |
| VECO@2004-01-02 | VECO | -0.062% | 37.4% | 2517 |
| ITMN@2004-01-02 |  | -0.061% | 36.9% | 691 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00287 | 193.5% | -0.5545% | 33.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00183 | 281.1% | -0.5136% | 30.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00258 | 170.8% | -0.4412% | 26.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00276 | 130.0% | 0.3588% | -21.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00318 | 98.0% | -0.3116% | 18.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00166 | 168.1% | 0.2785% | -16.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00092 | 295.4% | -0.2732% | 16.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00159 | 171.6% | 0.2727% | -16.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00201 | 130.4% | -0.2619% | 15.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 230.9% | 0.2467% | -14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.12 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **57,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
