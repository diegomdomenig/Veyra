# r2_fq90_profit_threshold_cross__fcf_n4_small

Free-cash-flow crossing, streak 4, events outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 30% / 13% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0069 / 2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 1.78% |
| daily turnover | 7.4% |
| cost-model cost a year | 5.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.61% / 0.37% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.64 |
| residual Sharpe after momentum and reversal | 0.76 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.61 |
| rank IC x 100 | 0.10 | -0.19 |
| IC t-stat | 0.94 | -1.57 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.02 |
| Sharpe, gross, best-net half-life | 0.81 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.38 |
| best-net half-life | 0 | 0 |
| style R² | 0.18 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.76** | 0.29 | -0.04 | 0.13 |
| unsmoothed (h0) | 0.81 | 0.76 | 0.29 | -0.04 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.16 | 0.06 | 0.00 | -0.04 | 0.04 | 0.32 | 0.05 | -0.02 | 0.09 | -0.16 | -0.16 | -0.06 | -0.09 | 0.21 | 0.18 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.49 | 0.81 | 1.78% | 0.93% | 7.4% |
| 2 | 0.32 | 0.56 | 1.13% | 0.64% | 5.1% |
| 5 | 0.15 | 0.38 | 0.53% | 0.55% | 4.4% |
| 10 | -0.01 | 0.21 | -0.02% | 0.49% | 3.9% |
| 20 | -0.14 | 0.06 | -0.48% | 0.45% | 3.6% |
| 40 | -0.28 | -0.07 | -0.89% | 0.41% | 3.3% |
| 60 | -0.36 | -0.15 | -1.10% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.05 | 0.00 | -0.03 | -0.03 | -0.05 | -0.08 | -0.05 | -0.06 | -0.02 | -0.05 | -0.05 | -0.08 | -0.05 | -0.07 | -0.08 | -0.08 | -0.13 | -0.11 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 1.12 | 0.61 | 1.12 | 0.61 | 1.12 | 0.61 |
| 2013 | -0.08 | 3.61 | 3.26 | 3.61 | 3.26 | 3.61 | 3.26 |
| 2014 | -0.70 | 2.25 | 1.86 | 2.25 | 1.86 | 2.25 | 1.86 |
| 2015 | 0.56 | 1.42 | 1.07 | 1.42 | 1.07 | 1.42 | 1.07 |
| 2016 | 0.30 | -0.05 | -0.37 | -0.05 | -0.37 | -0.05 | -0.37 |
| 2017 | 0.03 | 1.70 | 1.38 | 1.70 | 1.38 | 1.70 | 1.38 |
| 2018 | 0.20 | 0.31 | -0.06 | 0.31 | -0.06 | 0.31 | -0.06 |
| 2019 | 0.27 | 0.22 | -0.07 | 0.22 | -0.07 | 0.22 | -0.07 |
| 2020 | -0.31 | -0.81 | -1.03 | -0.81 | -1.03 | -0.81 | -1.03 |
| 2021 | 0.86 | 0.94 | 0.55 | 0.94 | 0.55 | 0.94 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: -6% of the gross P&L (30% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.74% against 2.96%).
- Against the market: long side 2.61% a year (Sharpe 0.83), short side 0.37% (Sharpe 0.09; positive = its names lagged the market); long share 87%. Raw: long 10.09%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 2.28% | 0.82 | 0.63 |
| mid | 27% | 0.82% | 0.36 | 0.32 |
| high | -4% | -0.13% | -0.12 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.266% | -9.0% | 943 |
| FLGT@2016-09-29 | FLGT | -0.171% | -5.8% | 441 |
| CDE@2004-01-02 | CDE | 0.164% | 5.5% | 1731 |
| EDMC@2009-10-02 | EDMC | 0.159% | 5.4% | 85 |
| TROX@2012-06-18 | TROX | 0.138% | 4.7% | 1291 |
| PBF@2012-12-13 | PBF | -0.133% | -4.5% | 1099 |
| TWGP@2004-10-21 | TWGP | 0.126% | 4.3% | 440 |
| ARC@2004-02-12 | HTH | 0.120% | 4.0% | 2364 |
| GBX@2004-01-02 | GBX | 0.120% | 4.0% | 2495 |
| AAOI@2013-09-26 | AAOI | 0.115% | 3.9% | 1553 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00975 | 81.1% | -0.7902% | -2.7% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.01104 | -67.2% | 0.7418% | 2.5% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.01218 | -59.5% | 0.7247% | 2.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.01030 | 62.9% | 0.6482% | 2.2% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.01083 | 59.8% | -0.6477% | -2.2% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.01044 | 61.5% | -0.6419% | -2.2% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.01071 | 58.6% | -0.6274% | -2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00549 | 103.9% | -0.5708% | -1.9% |  |
| 2020-02-05 | PBYI@2012-10-19 | PBYI | 0.01429 | 37.7% | 0.5384% | 1.8% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00740 | -72.3% | 0.5350% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.09 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **91,625**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
