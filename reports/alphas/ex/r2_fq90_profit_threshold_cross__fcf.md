# r2_fq90_profit_threshold_cross__fcf

Free cash flow (cfo_q - capex_q, 10-Q dated) in place of net income, streak 8.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -98% / 43% / 23% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0017 / -0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.71 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 1.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.29 |
| residual Sharpe after momentum and reversal | 0.38 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.25 |
| rank IC x 100 | 0.47 | 0.36 |
| IC t-stat | 2.85 | 2.73 |
| P&L t-stat, gross, unsmoothed | 1.71 | 0.91 |
| Sharpe, gross, best-net half-life | 0.53 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.38** | 0.27 | 0.04 | 0.14 |
| unsmoothed (h0) | 0.53 | 0.38 | 0.27 | 0.04 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | 0.16 | -0.02 | -0.05 | 0.07 | 0.34 | -0.06 | 0.07 | 0.03 | -0.17 | -0.18 | -0.09 | -0.17 | 0.26 | 0.19 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.26 | 0.53 | 0.86% | 0.62% | 5.0% |
| 2 | 0.13 | 0.36 | 0.42% | 0.50% | 3.9% |
| 5 | 0.04 | 0.25 | 0.11% | 0.45% | 3.6% |
| 10 | -0.07 | 0.14 | -0.23% | 0.41% | 3.3% |
| 20 | -0.19 | 0.02 | -0.58% | 0.38% | 3.0% |
| 40 | -0.27 | -0.06 | -0.75% | 0.35% | 2.8% |
| 60 | -0.28 | -0.06 | -0.75% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.48 | 0.46 | 0.46 | 0.47 | 0.45 | 0.44 | 0.45 | 0.44 | 0.43 | 0.41 | 0.41 | 0.37 | 0.38 | 0.37 | 0.34 | 0.35 | 0.37 | 0.36 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.06 | 0.80 | 1.06 | 0.80 | 1.06 | 0.80 |
| 2013 | 0.20 | 3.15 | 2.82 | 3.15 | 2.82 | 3.15 | 2.82 |
| 2014 | -0.21 | 2.21 | 1.84 | 2.21 | 1.84 | 2.21 | 1.84 |
| 2015 | 1.14 | -0.50 | -0.81 | -0.50 | -0.81 | -0.50 | -0.81 |
| 2016 | 0.81 | 0.13 | -0.14 | 0.13 | -0.14 | 0.13 | -0.14 |
| 2017 | -0.15 | 0.59 | 0.30 | 0.59 | 0.30 | 0.59 | 0.30 |
| 2018 | -0.24 | 1.09 | 0.79 | 1.09 | 0.79 | 1.09 | 0.79 |
| 2019 | 0.62 | 0.79 | 0.52 | 0.79 | 0.52 | 0.79 | 0.52 |
| 2020 | 0.33 | -0.90 | -1.09 | -0.90 | -1.09 | -0.90 | -1.09 |
| 2021 | 1.90 | -0.02 | -0.31 | -0.02 | -0.31 | -0.02 | -0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -98% of the gross P&L (43% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.59% against 1.73%).
- Against the market: long side 0.52% a year (Sharpe 0.25), short side 1.23% (Sharpe 0.39; positive = its names lagged the market); long share 30%. Raw: long 7.79%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 1.40% | 0.67 | 0.36 |
| mid | -0% | -0.01% | -0.00 | 0.33 |
| high | 20% | 0.34% | 0.19 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.306% | -17.6% | 943 |
| EDMC@2009-10-02 | EDMC | 0.195% | 11.2% | 106 |
| VRTX@2004-01-02 | VRTX | 0.152% | 8.8% | 2476 |
| TWGP@2004-10-21 | TWGP | 0.130% | 7.5% | 421 |
| ENDP@2004-01-02 | ENDP | 0.126% | 7.3% | 1907 |
| CLF@2004-01-02 | CLF | 0.116% | 6.7% | 2182 |
| AEGR@2010-10-22 | AEGR | -0.107% | -6.2% | 817 |
| HUN@2005-02-11 | HUN | -0.101% | -5.8% | 2476 |
| SPWRA@2008-09-30 | SPWR | 0.099% | 5.7% | 2290 |
| PRTY@2015-04-16 | PRTY | 0.097% | 5.6% | 776 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.02266 | 55.4% | 1.2546% | 7.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00930 | 81.1% | -0.7541% | -4.4% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.01087 | 59.8% | -0.6502% | -3.8% |  |
| 2014-02-19 | ZLC@2004-01-02 | ZLC | 0.01611 | 40.3% | 0.6492% | 3.7% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00958 | -67.2% | 0.6437% | 3.7% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00863 | -72.3% | 0.6243% | 3.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00666 | -87.3% | 0.5815% | 3.4% | yes |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01255 | -45.8% | -0.5755% | -3.3% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.00980 | -58.7% | 0.5752% | 3.3% |  |
| 2020-03-27 | CRC@2014-12-01 | CRC | 0.01210 | -46.6% | -0.5633% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.54 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **91,198**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
