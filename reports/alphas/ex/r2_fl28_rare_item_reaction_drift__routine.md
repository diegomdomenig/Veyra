# r2_fl28_rare_item_reaction_drift__routine

FL28 routine leg only: sum of z0 over non-earnings 8-Ks whose item surprisal rank u is below 1/3, held sessions t0+1 .. t0+10 (expected to fade: a negative result supports the thesis).

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 20% / -40% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.92 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.33% / 0.74% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.31 |
| residual Sharpe after momentum and reversal | 0.18 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.27 |
| rank IC x 100 | -0.27 | -0.30 |
| IC t-stat | -1.92 | -2.52 |
| P&L t-stat, gross, unsmoothed | -1.03 | -1.05 |
| Sharpe, gross, best-net half-life | 0.26 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.18** | 0.11 | -0.02 | 0.11 |
| unsmoothed (h0) | -0.31 | -0.18 | 0.02 | -0.10 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.14 | 0.02 | 0.01 | -0.01 | -0.05 | 0.28 | 0.03 | 0.11 | 0.17 | -0.12 | -0.16 | -0.10 | -0.15 | 0.07 | 0.12 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.26 | -0.31 | -4.45% | 3.60% | 28.6% |
| 2 | -1.89 | -0.38 | -3.49% | 2.54% | 20.2% |
| 5 | -1.59 | -0.30 | -2.69% | 1.93% | 15.4% |
| 10 | -1.28 | -0.23 | -2.01% | 1.41% | 11.2% |
| 20 | -0.88 | -0.06 | -1.32% | 0.98% | 7.8% |
| 40 | -0.50 | 0.14 | -0.75% | 0.71% | 5.6% |
| 60 | -0.30 | 0.26 | -0.46% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.19 | -0.23 | -0.08 | -0.18 | -0.14 | -0.01 | -0.11 | 0.02 | 0.01 | 0.05 | -0.04 | -0.08 | -0.13 | -0.10 | -0.15 | -0.19 | -0.22 | -0.20 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.66 | 2.13 | 1.50 | 0.67 | -1.56 | 2.13 | 1.50 |
| 2013 | 0.01 | 1.29 | 0.62 | 0.25 | -1.96 | 1.29 | 0.62 |
| 2014 | -0.25 | 0.75 | 0.07 | -0.36 | -2.87 | 0.75 | 0.07 |
| 2015 | 0.19 | 0.45 | -0.04 | 0.78 | -1.25 | 0.45 | -0.04 |
| 2016 | -0.47 | -0.99 | -1.50 | -0.88 | -2.66 | -0.99 | -1.50 |
| 2017 | 0.73 | -0.54 | -1.24 | 0.03 | -2.11 | -0.54 | -1.24 |
| 2018 | -0.91 | -0.73 | -1.32 | -1.94 | -4.11 | -0.73 | -1.32 |
| 2019 | -0.30 | -0.15 | -0.75 | -0.75 | -2.64 | -0.15 | -0.75 |
| 2020 | -0.40 | -0.01 | -0.42 | -0.99 | -2.52 | -0.01 | -0.42 |
| 2021 | -0.59 | 0.85 | 0.31 | 0.37 | -1.28 | 0.85 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: -43% of the gross P&L (20% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.34% against 0.40%).
- Against the market: long side -0.33% a year (Sharpe -0.28), short side 0.74% (Sharpe 0.50; positive = its names lagged the market); long share -81%. Raw: long 7.53%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.31% | 0.32 | 0.29 |
| mid | -24% | -0.10% | -0.09 | 0.31 |
| high | 46% | 0.18% | 0.18 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.142% | -35.8% | 1595 |
| SRNE@2013-10-25 | SRNE | -0.100% | -25.1% | 885 |
| AERI@2013-10-25 | AERI | -0.092% | -23.2% | 1723 |
| AXSM@2015-11-19 | AXSM | 0.077% | 19.4% | 695 |
| TDSC@2004-01-02 | DDD | 0.076% | 19.1% | 2434 |
| NAV@2004-01-02 |  | -0.074% | -18.6% | 2411 |
| SEAS@2013-04-19 | SEAS | -0.064% | -16.1% | 1932 |
| PBYI@2012-10-19 | PBYI | 0.055% | 13.8% | 1951 |
| DALw@2007-04-26 | DAL | 0.053% | 13.4% | 2517 |
| MIMS@2004-01-02 | BIOS | 0.051% | 12.9% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.01033 | 86.9% | -0.8972% | -22.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00759 | -48.4% | 0.3675% | 9.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00271 | 112.4% | 0.3049% | 7.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00349 | 74.6% | -0.2604% | -6.6% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | -0.00408 | 60.6% | -0.2474% | -6.2% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | -0.00988 | 25.0% | -0.2470% | -6.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00316 | 70.5% | 0.2231% | 5.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2180% | -5.5% |  |
| 2021-03-11 | VUZI@2015-01-28 | VUZI | 0.01051 | 20.5% | 0.2155% | 5.4% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00277 | 77.5% | 0.2147% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 96% of the gross P&L (31% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe -0.36 (return a year -0.69% against -0.60%).
- Against the market: long side -1.29% a year (Sharpe -0.74), short side 0.66% (Sharpe 0.36; positive = its names lagged the market); long share 206%. Raw: long 6.60%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -108% | 0.65% | 0.53 | 0.28 |
| mid | 120% | -0.72% | -0.53 | 0.31 |
| high | 88% | -0.53% | -0.41 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | 0.114% | -18.9% | 1592 |
| ACOR@2006-02-10 | ACOR | 0.109% | -18.0% | 1929 |
| CHGO@2004-01-02 | BJRI | 0.096% | -15.9% | 2517 |
| PATK@2004-01-02 | PATK | 0.095% | -15.8% | 1491 |
| OII@2004-01-02 | OII | -0.094% | 15.6% | 2075 |
| PLT@2004-01-02 | POLY | -0.090% | 14.8% | 2517 |
| ANF@2004-01-02 | ANF | -0.088% | 14.5% | 2517 |
| CADE@2017-04-13 | CADE | -0.083% | 13.8% | 775 |
| ARIA@2004-01-02 |  | 0.079% | -13.1% | 1257 |
| AAOI@2013-09-26 | AAOI | 0.079% | -13.0% | 1553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00582 | 81.4% | 0.4733% | -7.9% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00526 | 81.6% | -0.4292% | 7.1% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00545 | -69.4% | 0.3782% | -6.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00436 | -85.4% | 0.3724% | -6.2% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00424 | 87.0% | -0.3685% | 6.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00487 | 74.6% | -0.3632% | 6.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00362 | 99.8% | -0.3609% | 6.0% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00535 | 59.0% | 0.3153% | -5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00328 | 95.2% | 0.3124% | -5.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00359 | 86.9% | -0.3121% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.28 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **22,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
