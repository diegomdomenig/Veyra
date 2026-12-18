# r2_fs42_bb_price_anchor__nw

ln(anchor / close of t-1) without the intensity weight.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 13% / 24% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.03 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.76% / -0.10% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.48 |
| residual Sharpe after momentum and reversal | 0.56 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.47 |
| rank IC x 100 | -0.02 | -0.02 |
| IC t-stat | -0.32 | -0.32 |
| P&L t-stat, gross, unsmoothed | 1.55 | 1.56 |
| Sharpe, gross, best-net half-life | 0.44 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.21 |
| best-net half-life | 2 | 5 |
| style R² | 0.45 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.56** | -0.47 | 0.39 | 0.42 |
| unsmoothed (h0) | 0.51 | 0.56 | -0.47 | 0.39 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.25 | -0.06 | -0.09 | 0.06 | 0.16 | -0.54 | -0.24 | -0.20 | -0.21 | 0.24 | 0.29 | 0.25 | 0.26 | -0.13 | 0.45 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.51 | 0.12% | 1.69% | 13.4% |
| 2 | 0.14 | 0.44 | 0.54% | 0.88% | 7.0% |
| 5 | 0.12 | 0.36 | 0.43% | 0.66% | 5.2% |
| 10 | 0.04 | 0.26 | 0.13% | 0.54% | 4.2% |
| 20 | -0.06 | 0.14 | -0.20% | 0.45% | 3.5% |
| 40 | -0.13 | 0.05 | -0.46% | 0.38% | 3.0% |
| 60 | -0.19 | -0.02 | -0.65% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.04 | -0.07 | -0.08 | -0.07 | -0.07 | -0.09 | -0.11 | -0.10 | -0.10 | -0.11 | -0.09 | -0.08 | -0.08 | -0.07 | -0.08 | -0.07 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.92 | 1.24 | 1.92 | 1.24 | 2.04 | 1.65 |
| 2013 | 0.12 | 0.95 | 0.21 | 0.95 | 0.21 | 0.79 | 0.35 |
| 2014 | 0.18 | -0.15 | -0.90 | -0.15 | -0.90 | -0.34 | -0.79 |
| 2015 | -0.31 | -1.07 | -1.58 | -1.07 | -1.58 | -1.28 | -1.58 |
| 2016 | -0.04 | -0.11 | -0.80 | -0.11 | -0.80 | -0.24 | -0.64 |
| 2017 | -0.08 | -0.03 | -0.66 | -0.03 | -0.66 | 0.10 | -0.27 |
| 2018 | -0.33 | -0.74 | -1.25 | -0.74 | -1.25 | -0.77 | -1.07 |
| 2019 | 0.01 | 1.18 | 0.63 | 1.18 | 0.63 | 1.11 | 0.79 |
| 2020 | 0.05 | 1.59 | 1.31 | 1.59 | 1.31 | 1.45 | 1.27 |
| 2021 | -0.01 | 0.69 | 0.21 | 0.69 | 0.21 | 0.73 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 2.02% against 2.06%).
- Against the market: long side 2.07% a year (Sharpe 0.72), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 9.95%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -22% | -0.45% | -0.30 | 0.22 |
| mid | 29% | 0.60% | 0.32 | 0.31 |
| high | 93% | 1.91% | 0.71 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.231% | 11.2% | 1940 |
| QDEL@2004-01-02 | QDEL | 0.218% | 10.6% | 670 |
| KMRT@2004-01-02 | SHLD | 0.151% | 7.3% | 104 |
| QCOM@2004-01-02 | QCOM | 0.135% | 6.6% | 1493 |
| VRTS@2009-01-02 | VRTS | -0.132% | -6.4% | 1526 |
| ASIXw@2016-09-15 | ASIX | -0.130% | -6.3% | 451 |
| EBAY@2004-01-02 | EBAY | 0.130% | 6.3% | 1365 |
| DDS@2004-01-02 | DDS | 0.125% | 6.1% | 1392 |
| GTLS@2006-07-26 | GTLS | -0.113% | -5.5% | 74 |
| AAWW@2006-05-31 | AAWW | -0.112% | -5.4% | 1666 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01310 | 51.9% | 0.6793% | 3.3% |  |
| 2020-03-24 | LCC@2005-09-27 | AAL | 0.01585 | 35.8% | 0.5674% | 2.8% |  |
| 2020-10-12 | DDS@2004-01-02 | DDS | 0.02025 | 27.0% | 0.5472% | 2.7% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.02225 | -24.3% | -0.5416% | -2.6% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.01837 | -28.1% | 0.5170% | 2.5% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.01053 | 46.9% | -0.4935% | -2.4% |  |
| 2017-03-01 | PANW@2012-07-20 | PANW | 0.02041 | -24.2% | -0.4931% | -2.4% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.01352 | -35.2% | -0.4755% | -2.3% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | 0.01960 | 23.2% | 0.4557% | 2.2% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00735 | 59.8% | 0.4397% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.05 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **20,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
