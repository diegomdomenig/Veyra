# r2_ea71_runup_reversal_into_release__lb1_1530_z

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), regular reporters, JR weight; z-scored.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.30 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.51 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 25% / 4% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 3.12 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0086 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -3.04 |
| annual return, net of 5 bps | -1.49% |
| daily turnover | 25.0% |
| cost-model cost a year | 17.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.77% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.45 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.45 |
| residual Sharpe after momentum and reversal | 0.30 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.55 |
| rank IC x 100 | 0.29 | 0.23 |
| IC t-stat | 3.12 | 2.20 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.47 |
| Sharpe, gross, best-net half-life | 0.35 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.23 |
| best-net half-life | 2 | 10 |
| style R² | 0.04 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.43 | **0.30** | -0.05 | 0.17 | 0.05 |
| unsmoothed (h0) | 0.38 | 0.37 | 0.04 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | 0.02 | -0.02 | -0.00 | 0.01 | 0.00 | -0.16 | 0.00 | -0.04 | 0.04 | 0.03 | -0.00 | 0.06 | 0.01 | 0.04 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.38 | -4.03% | 6.65% | 52.8% |
| 2 | -0.30 | 0.35 | -1.49% | 3.15% | 25.0% |
| 5 | -0.35 | 0.43 | -1.05% | 2.22% | 17.6% |
| 10 | -0.38 | 0.39 | -1.04% | 1.97% | 15.7% |
| 20 | -0.55 | -0.04 | -1.11% | 0.84% | 6.7% |
| 40 | -0.78 | -0.38 | -1.41% | 0.54% | 4.3% |
| 60 | -0.83 | -0.45 | -1.47% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.11 | -0.05 | 0.05 | -0.07 | -0.04 | -0.05 | 0.05 | 0.08 | -0.05 | -0.01 | 0.07 | 0.02 | 0.16 | -0.10 | -0.04 | 0.10 | -0.04 | -0.10 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.17 | 0.62 | -0.46 | -0.42 | -1.91 | 0.01 | -1.12 |
| 2015 | 0.39 | -0.25 | -1.22 | -0.17 | -1.21 | -0.09 | -1.13 |
| 2016 | 0.63 | 0.50 | -0.50 | 0.98 | -0.25 | 0.71 | -0.13 |
| 2017 | 0.22 | 0.84 | -0.49 | 0.55 | -0.71 | 0.97 | -0.36 |
| 2018 | 0.27 | -0.21 | -1.15 | 0.58 | -0.43 | 0.13 | -0.46 |
| 2019 | -0.06 | -0.54 | -1.46 | -0.41 | -1.51 | -0.97 | -1.79 |
| 2020 | 0.59 | 1.73 | 1.11 | 1.25 | 0.35 | 0.66 | 0.04 |
| 2021 | -0.07 | 0.63 | -0.28 | 0.29 | -0.78 | 1.47 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.43

- Top 1% of name-days: 41% of the gross P&L (25% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.48% against 1.29%).
- Against the market: long side 0.78% a year (Sharpe 0.33), short side 0.50% (Sharpe 0.21; positive = its names lagged the market); long share 61%. Raw: long 4.00%, short -2.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -44% | -0.57% | -0.32 | 0.17 |
| mid | 107% | 1.39% | 0.85 | 0.17 |
| high | 36% | 0.47% | 0.30 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLXS@2004-01-02 | PLXS | 0.151% | 11.7% | 1015 |
| UNH@2004-01-02 | UNH | 0.134% | 10.4% | 972 |
| BLK@2004-01-02 | BLK | 0.127% | 9.9% | 807 |
| APHA@2018-11-02 | APHA | -0.121% | -9.4% | 48 |
| STMP@2004-01-02 | STMP | -0.120% | -9.3% | 467 |
| SABR@2014-04-17 | SABR | -0.102% | -7.9% | 325 |
| HBHC@2004-01-02 | HWC | -0.095% | -7.4% | 880 |
| ABER@2004-01-02 | DDC | -0.094% | -7.2% | 82 |
| IRBT@2005-11-09 | IRBT | 0.087% | 6.7% | 1099 |
| URI@2004-01-02 | URI | 0.086% | 6.7% | 978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-14 | CPHD@2004-01-02 | CPHD | 0.06922 | -21.6% | -1.4959% | -11.6% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.04918 | 21.1% | -1.0377% | -8.1% |  |
| 2016-04-14 | ABER@2004-01-02 | DDC | 0.09756 | -8.5% | -0.8332% | -6.5% |  |
| 2020-04-17 | LLNW@2007-06-08 | LLNW | -0.05687 | -13.6% | 0.7748% | 6.0% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.01371 | -54.0% | -0.7404% | -5.7% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.01121 | 65.5% | -0.7343% | -5.7% |  |
| 2015-10-15 | CPHD@2004-01-02 | CPHD | 0.10391 | 6.7% | 0.6961% | 5.4% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | -0.03002 | 23.1% | -0.6936% | -5.4% |  |
| 2018-10-19 | OZRK@2004-01-02 | OZK | 0.02475 | -26.8% | -0.6625% | -5.1% |  |
| 2014-04-16 | ADTN@2004-01-02 | ADTN | -0.07307 | -9.0% | 0.6546% | 5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -14% of the gross P&L (25% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 3.36% against 2.70%).
- Against the market: long side -0.42% a year (Sharpe -0.08), short side 3.12% (Sharpe 0.59; positive = its names lagged the market); long share -15%. Raw: long 1.78%, short 0.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.83% | 0.17 | 0.11 |
| mid | 56% | 1.51% | 0.38 | 0.11 |
| high | 13% | 0.36% | 0.10 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | 0.559% | 20.7% | 48 |
| MYGN@2004-01-02 | MYGN | -0.458% | -17.0% | 89 |
| VRAY@2016-03-31 | VRAY | -0.449% | -16.6% | 8 |
| RRGB@2004-01-02 | RRGB | 0.389% | 14.4% | 44 |
| LXU@2004-01-02 | LXU | -0.382% | -14.2% | 39 |
| URBN@2004-01-02 | URBN | -0.363% | -13.5% | 49 |
| AEOS@2004-01-02 | AEO | 0.330% | 12.2% | 23 |
| XONE@2013-02-07 | XONE | 0.321% | 11.9% | 22 |
| NVAX@2004-01-02 | NVAX | -0.303% | -11.2% | 13 |
| KRNT@2015-04-02 | KRNT | -0.296% | -10.9% | 29 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-11 | OMER@2009-10-08 | OMER | -0.18459 | -25.5% | 4.7012% | 17.4% |  |
| 2018-05-24 | LXFT@2013-06-26 | LXFT | -0.15152 | -24.4% | 3.7004% | 13.7% |  |
| 2017-05-17 | RRGB@2004-01-02 | RRGB | 0.15905 | 23.1% | 3.6746% | 13.6% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | 0.07826 | 45.1% | 3.5326% | 13.1% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | -0.07127 | 46.3% | -3.2982% | -12.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.06057 | -54.0% | -3.2709% | -12.1% |  |
| 2015-11-09 | LXU@2004-01-02 | LXU | 0.17017 | -19.2% | -3.2609% | -12.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.04646 | 62.5% | -2.9053% | -10.8% |  |
| 2016-08-10 | MYGN@2004-01-02 | MYGN | 0.08529 | -33.1% | -2.8257% | -10.5% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.13171 | -19.8% | 2.6098% | 9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.49 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **69,526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
