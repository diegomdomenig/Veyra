# r2_ea19_streak_break__fade42

EA19 reversed (see __fade21); held 42 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.30 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.21 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 156% / 39% / 70% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.70 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.52.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.05 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.13 | -0.04 |
| residual Sharpe after momentum and reversal | 0.30 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.05 |
| rank IC x 100 | -0.36 | -0.31 |
| IC t-stat | -1.99 | -1.87 |
| P&L t-stat, gross, unsmoothed | 0.40 | -0.11 |
| Sharpe, gross, best-net half-life | 0.19 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.29 |
| best-net half-life | 5 | 60 |
| style R² | 0.03 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.22 | **0.30** | -0.02 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.13 | 0.19 | -0.01 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | -0.09 | 0.01 | 0.00 | -0.03 | -0.03 | 0.09 | 0.02 | -0.04 | 0.03 | -0.00 | 0.05 | -0.02 | -0.03 | 0.03 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | 0.13 | -1.12% | 1.21% | 9.6% |
| 2 | -0.30 | 0.22 | -0.62% | 0.89% | 7.1% |
| 5 | -0.27 | 0.19 | -0.57% | 0.76% | 6.1% |
| 10 | -0.46 | -0.13 | -0.99% | 0.50% | 4.0% |
| 20 | -0.55 | -0.24 | -1.10% | 0.42% | 3.3% |
| 40 | -0.44 | -0.13 | -0.78% | 0.35% | 2.8% |
| 60 | -0.29 | 0.03 | -0.48% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.32 | -0.35 | -0.35 | -0.41 | -0.39 | -0.29 | -0.33 | -0.45 | -0.46 | -0.39 | -0.37 | -0.27 | -0.33 | -0.25 | -0.26 | -0.24 | -0.25 | -0.11 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.59 | -0.94 | -1.33 | -0.47 | -0.93 | -0.55 | -0.91 |
| 2014 | -0.63 | -0.16 | -0.81 | -0.61 | -1.44 | 0.46 | -0.12 |
| 2015 | 0.18 | 0.71 | 0.17 | -0.60 | -1.28 | 0.85 | 0.37 |
| 2016 | 0.00 | 0.20 | -0.33 | 0.05 | -0.62 | 0.01 | -0.48 |
| 2017 | -0.74 | 1.09 | 0.41 | 0.77 | -0.10 | 0.81 | 0.22 |
| 2018 | -0.56 | 0.30 | -0.25 | 0.52 | -0.20 | -0.02 | -0.50 |
| 2019 | -1.18 | -0.60 | -1.28 | -0.77 | -1.58 | -0.37 | -1.00 |
| 2020 | 0.06 | 1.00 | 0.54 | 1.45 | 0.86 | 0.63 | 0.21 |
| 2021 | -0.43 | -0.30 | -0.83 | 0.09 | -0.66 | -0.36 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.22

- Top 1% of name-days: 156% of the gross P&L (39% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.43% against 0.45%).
- Against the market: long side 0.79% a year (Sharpe 0.43), short side -0.34% (Sharpe -0.20; positive = its names lagged the market); long share 177%. Raw: long 5.73%, short -5.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 206% | 0.94% | 0.65 | 0.24 |
| mid | 64% | 0.29% | 0.20 | 0.25 |
| high | -170% | -0.77% | -0.68 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.117% | -25.8% | 1866 |
| TLRY@2018-07-19 | TLRY | -0.113% | -24.9% | 531 |
| KPTI@2013-11-06 | KPTI | 0.108% | 23.7% | 1498 |
| GPAC@2015-10-29 | PRPL | 0.098% | 21.6% | 393 |
| ACAD@2004-05-27 | ACAD | 0.092% | 20.3% | 1866 |
| CVT@2013-08-09 |  | 0.087% | 19.2% | 255 |
| BCEI@2011-12-15 |  | 0.084% | 18.6% | 1248 |
| NKTR@2004-01-02 | NKTR | -0.084% | -18.4% | 1866 |
| OSUR@2004-01-02 | OSUR | 0.083% | 18.2% | 1044 |
| LPI@2011-12-15 | LPI | 0.079% | 17.3% | 1274 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01216 | 65.4% | 0.7951% | 17.5% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.01127 | -45.4% | -0.5123% | -11.3% |  |
| 2015-07-07 | DEPO@2004-01-02 | DEPO | 0.01296 | 38.7% | 0.5011% | 11.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00664 | 74.1% | 0.4920% | 10.9% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | -0.01578 | 30.7% | -0.4851% | -10.7% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | -0.01294 | -33.8% | 0.4369% | 9.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00638 | 65.2% | -0.4160% | -9.2% |  |
| 2015-10-07 | CPA@2005-12-15 | CPA | 0.02259 | 17.7% | 0.3988% | 8.8% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00643 | 60.8% | -0.3908% | -8.6% |  |
| 2017-02-02 | MJN@2009-02-11 | MJN | 0.01809 | 21.4% | 0.3873% | 8.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 163% of the gross P&L (40% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.21% against 0.27%).
- Against the market: long side 0.73% a year (Sharpe 0.39), short side -0.47% (Sharpe -0.27; positive = its names lagged the market); long share 280%. Raw: long 5.76%, short -5.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 283% | 0.75% | 0.52 | 0.23 |
| mid | 75% | 0.20% | 0.13 | 0.24 |
| high | -258% | -0.69% | -0.60 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | -0.103% | -38.9% | 1770 |
| GPAC@2015-10-29 | PRPL | 0.100% | 37.7% | 377 |
| CVT@2013-08-09 |  | 0.099% | 37.3% | 239 |
| NKTR@2004-01-02 | NKTR | -0.099% | -37.2% | 1770 |
| RRGB@2004-01-02 | RRGB | -0.092% | -34.4% | 1770 |
| MU@2004-01-02 | MU | -0.081% | -30.4% | 1770 |
| AGIO@2013-07-24 | AGIO | -0.080% | -30.3% | 1564 |
| BCEI@2011-12-15 |  | 0.080% | 30.1% | 1184 |
| ACAD@2004-05-27 | ACAD | 0.080% | 29.9% | 1770 |
| TTPH@2013-03-20 | TTPH | -0.078% | -29.4% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01352 | 65.4% | 0.8841% | 33.3% |  |
| 2019-10-04 | AVYA@2018-01-17 | AVYA | -0.01997 | 30.7% | -0.6136% | -23.1% |  |
| 2015-07-07 | DEPO@2004-01-02 | DEPO | 0.01561 | 38.7% | 0.6034% | 22.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00664 | 74.1% | 0.4924% | 18.5% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | -0.01411 | -33.8% | 0.4764% | 17.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00647 | 65.2% | -0.4214% | -15.9% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | 0.00905 | 44.1% | 0.3990% | 15.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00638 | 60.8% | -0.3883% | -14.6% |  |
| 2017-02-02 | MJN@2009-02-11 | MJN | 0.01809 | 21.4% | 0.3873% | 14.6% |  |
| 2018-01-09 | NKTR@2004-01-02 | NKTR | -0.02039 | 18.5% | -0.3775% | -14.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.26 | -0.54 |

## Trials

Trials in this window, every evaluation counted: **50,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
