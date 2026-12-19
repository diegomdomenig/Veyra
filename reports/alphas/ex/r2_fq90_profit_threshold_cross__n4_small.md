# r2_fq90_profit_threshold_cross__n4_small

Streak 4, events outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.06 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.15 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -310% / 28% / 157% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.79 |
| IC t-stat (Newey-West, 10 lags) | -2.57 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0068 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 5.1% |
| cost-model cost a year | 3.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.10 |
| residual Sharpe after momentum and reversal | -0.06 | 0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.11 |
| rank IC x 100 | -0.32 | -0.32 |
| IC t-stat | -2.57 | -2.51 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.32 |
| Sharpe, gross, best-net half-life | 0.09 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.16 |
| best-net half-life | 2 | 0 |
| style R² | 0.19 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **-0.06** | 0.34 | 0.06 | 0.17 |
| unsmoothed (h0) | 0.14 | -0.06 | 0.34 | 0.06 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | 0.05 | -0.00 | 0.00 | 0.08 | 0.36 | -0.05 | 0.09 | 0.11 | -0.16 | -0.18 | -0.00 | -0.07 | 0.20 | 0.19 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.14 | -0.66% | 0.95% | 7.5% |
| 2 | -0.15 | 0.09 | -0.57% | 0.64% | 5.1% |
| 5 | -0.17 | 0.04 | -0.64% | 0.55% | 4.4% |
| 10 | -0.21 | -0.01 | -0.79% | 0.50% | 3.9% |
| 20 | -0.25 | -0.06 | -0.92% | 0.45% | 3.6% |
| 40 | -0.28 | -0.09 | -0.96% | 0.41% | 3.3% |
| 60 | -0.30 | -0.11 | -1.00% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.29 | -0.29 | -0.30 | -0.29 | -0.29 | -0.30 | -0.32 | -0.28 | -0.27 | -0.27 | -0.26 | -0.28 | -0.29 | -0.28 | -0.25 | -0.24 | -0.23 | -0.27 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.84 | 1.11 | 0.70 | 1.11 | 0.70 | 1.04 | 0.79 |
| 2013 | -0.39 | -0.31 | -0.73 | -0.31 | -0.73 | -0.59 | -0.93 |
| 2014 | -0.49 | -0.41 | -0.78 | -0.41 | -0.78 | -0.43 | -0.70 |
| 2015 | -0.21 | 0.17 | -0.11 | 0.17 | -0.11 | 0.14 | -0.07 |
| 2016 | -0.14 | -0.41 | -0.69 | -0.41 | -0.69 | -0.60 | -0.83 |
| 2017 | -0.50 | 0.87 | 0.54 | 0.87 | 0.54 | 0.76 | 0.52 |
| 2018 | -0.22 | -0.11 | -0.50 | -0.11 | -0.50 | -0.31 | -0.59 |
| 2019 | -0.34 | -0.38 | -0.72 | -0.38 | -0.72 | -0.27 | -0.52 |
| 2020 | -0.60 | -0.86 | -1.09 | -0.86 | -1.09 | -0.76 | -0.93 |
| 2021 | 0.49 | 2.65 | 2.26 | 2.65 | 2.26 | 2.47 | 2.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -310% of the gross P&L (28% of the absolute contributions); top 10 names: 157%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.55% against 0.54%).
- Against the market: long side 0.82% a year (Sharpe 0.22), short side -0.29% (Sharpe -0.06; positive = its names lagged the market); long share 156%. Raw: long 8.61%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.50% | 0.18 | 0.62 |
| mid | -39% | -0.21% | -0.09 | 0.33 |
| high | 45% | 0.24% | 0.25 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.194% | 36.0% | 1355 |
| SSP@2004-01-02 | SSP | 0.142% | 26.4% | 2055 |
| BCEI@2011-12-15 |  | 0.136% | 25.3% | 1590 |
| OMI@2004-01-02 | OMI | 0.128% | 23.6% | 1954 |
| EDMC@2009-10-02 | EDMC | 0.127% | 23.5% | 85 |
| VIRT@2015-04-16 | VIRT | -0.122% | -22.7% | 1074 |
| HGO@2006-07-26 | HUSA | 0.118% | 21.9% | 72 |
| UIS@2004-01-02 | UIS | 0.118% | 21.8% | 2506 |
| DLX@2004-01-02 | DLX | 0.117% | 21.7% | 1332 |
| STRP@2013-08-01 |  | -0.113% | -20.9% | 562 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00702 | 114.4% | -0.8025% | -14.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00918 | 83.0% | -0.7614% | -14.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00822 | -87.3% | 0.7182% | 13.3% | yes |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.01494 | -44.4% | 0.6627% | 12.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00834 | 75.0% | -0.6254% | -11.6% |  |
| 2016-10-27 | CYH@2004-01-02 | CYH | -0.01229 | -49.7% | 0.6104% | 11.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00725 | 84.2% | -0.6101% | -11.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00820 | 68.6% | 0.5628% | 10.4% |  |
| 2012-04-19 | HGO@2006-07-26 | HUSA | -0.01576 | -35.5% | 0.5601% | 10.4% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00927 | 55.7% | -0.5161% | -9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.40 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **91,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
