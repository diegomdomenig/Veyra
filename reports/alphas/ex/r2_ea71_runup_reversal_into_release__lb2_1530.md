# r2_ea71_runup_reversal_into_release__lb2_1530

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 2 ending at 15:30 of t (the partial day t and t-1), W(2), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.24 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.43 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 23% / 11% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 2.01 |
| IC t-stat (Newey-West, 10 lags) | 3.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0100 / 2.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -2.54 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 15.4% |
| cost-model cost a year | 8.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.73% / 0.34% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.48 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.48 |
| residual Sharpe after momentum and reversal | 0.24 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.61 |
| rank IC x 100 | 0.33 | 0.34 |
| IC t-stat | 3.39 | 2.97 |
| P&L t-stat, gross, unsmoothed | 0.92 | 1.42 |
| Sharpe, gross, best-net half-life | 0.39 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.21 |
| best-net half-life | 5 | 5 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.39 | **0.24** | -0.06 | 0.18 | 0.07 |
| unsmoothed (h0) | 0.30 | 0.25 | 0.02 | 0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.14 | 0.03 | -0.03 | 0.00 | 0.05 | -0.05 | -0.28 | 0.04 | -0.15 | 0.07 | 0.07 | -0.00 | 0.07 | -0.04 | 0.12 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.30 | -3.64% | 5.61% | 44.5% |
| 2 | -0.43 | 0.21 | -1.89% | 2.72% | 21.6% |
| 5 | -0.36 | 0.39 | -0.99% | 1.94% | 15.4% |
| 10 | -0.41 | 0.33 | -1.05% | 1.74% | 13.8% |
| 20 | -0.66 | -0.19 | -1.32% | 0.75% | 6.0% |
| 40 | -0.86 | -0.49 | -1.58% | 0.48% | 3.8% |
| 60 | -0.94 | -0.59 | -1.72% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.05 | 0.10 | 0.02 | -0.02 | 0.10 | -0.03 | -0.03 | -0.07 | 0.12 | 0.08 | 0.08 | 0.15 | -0.05 | -0.08 | -0.02 | -0.04 | -0.13 | -0.09 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.39 | 0.60 | -0.44 | -0.78 | -1.83 | 0.60 | -0.44 |
| 2015 | 0.62 | -1.16 | -2.32 | 0.42 | -0.80 | -1.16 | -2.32 |
| 2016 | 0.32 | 0.04 | -0.84 | 0.27 | -0.66 | 0.04 | -0.84 |
| 2017 | 0.51 | 0.54 | -0.57 | 0.97 | -0.19 | 0.54 | -0.57 |
| 2018 | 0.39 | -0.12 | -1.11 | 0.88 | -0.04 | -0.12 | -1.11 |
| 2019 | -0.03 | 0.09 | -0.79 | -0.55 | -1.29 | 0.09 | -0.79 |
| 2020 | 0.52 | 1.83 | 1.26 | 0.80 | -0.02 | 1.83 | 1.26 |
| 2021 | -0.08 | 0.44 | -0.37 | 0.40 | -0.89 | 0.44 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.39

- Top 1% of name-days: 9% of the gross P&L (23% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.16% against 1.08%).
- Against the market: long side 0.73% a year (Sharpe 0.33), short side 0.34% (Sharpe 0.15; positive = its names lagged the market); long share 68%. Raw: long 3.95%, short -2.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.03 | 0.16 |
| mid | 86% | 0.93% | 0.62 | 0.17 |
| high | 18% | 0.20% | 0.13 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNH@2004-01-02 | UNH | 0.141% | 13.0% | 972 |
| BLK@2004-01-02 | BLK | 0.127% | 11.8% | 807 |
| SCH@2004-01-02 | SCHW | 0.098% | 9.1% | 1206 |
| APHA@2018-11-02 | APHA | -0.093% | -8.7% | 48 |
| URI@2004-01-02 | URI | 0.092% | 8.5% | 978 |
| WTFC@2004-01-02 | WTFC | -0.090% | -8.4% | 635 |
| WFC@2004-01-02 | WFC | 0.088% | 8.1% | 683 |
| ABER@2004-01-02 | DDC | -0.087% | -8.1% | 82 |
| VET@2013-03-12 | VET | -0.077% | -7.1% | 61 |
| CMA@2004-01-02 | CMA | -0.076% | -7.1% | 1101 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.03984 | 21.1% | -0.8406% | -7.8% |  |
| 2015-10-14 | CPHD@2004-01-02 | CPHD | 0.03839 | -21.6% | -0.8296% | -7.7% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | -0.03433 | 23.1% | -0.7932% | -7.4% |  |
| 2016-04-14 | ABER@2004-01-02 | DDC | 0.08893 | -8.5% | -0.7594% | -7.1% |  |
| 2020-04-17 | LLNW@2007-06-08 | LLNW | -0.04792 | -13.6% | 0.6529% | 6.1% |  |
| 2021-07-23 | VNE@2018-07-02 | VNE | 0.01033 | 56.4% | 0.5823% | 5.4% |  |
| 2020-04-13 | WTFC@2004-01-02 | WTFC | 0.05935 | -9.5% | -0.5613% | -5.2% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00849 | 65.5% | -0.5564% | -5.2% |  |
| 2021-04-16 | STT@2004-01-02 | STT | -0.07393 | -7.0% | 0.5196% | 4.8% |  |
| 2015-10-14 | OZRK@2004-01-02 | OZRK | -0.08216 | -5.6% | 0.4566% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -71% of the gross P&L (23% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 2.82% against 2.06%).
- Against the market: long side 0.49% a year (Sharpe 0.10), short side 1.56% (Sharpe 0.31; positive = its names lagged the market); long share 24%. Raw: long 2.69%, short -0.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.77% | 0.17 | 0.11 |
| mid | 72% | 1.47% | 0.41 | 0.11 |
| high | -9% | -0.19% | -0.06 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRAY@2016-03-31 | VRAY | -0.463% | -22.5% | 8 |
| IRF@2004-01-02 | IRF | -0.338% | -16.4% | 9 |
| FL@2004-01-02 | FL | -0.332% | -16.1% | 34 |
| NVDA@2004-01-02 | NVDA | 0.323% | 15.7% | 83 |
| VREX@2017-01-30 | VREX | 0.315% | 15.3% | 44 |
| MYGN@2004-01-02 | MYGN | -0.290% | -14.1% | 89 |
| NVAX@2004-01-02 | NVAX | -0.288% | -14.0% | 13 |
| KRNT@2015-04-02 | KRNT | -0.276% | -13.4% | 29 |
| METH@2004-01-09 | MEI | 0.259% | 12.6% | 16 |
| CHS@2004-01-02 | CHS | -0.257% | -12.5% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.06374 | -54.0% | -3.4422% | -16.8% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.07117 | 47.2% | -3.3601% | -16.4% |  |
| 2020-05-13 | VREX@2017-01-30 | VREX | -0.09517 | -32.6% | 3.1033% | 15.1% |  |
| 2018-05-25 | FL@2004-01-02 | FL | -0.13728 | 20.2% | -2.7670% | -13.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.08005 | 33.8% | -2.7056% | -13.2% |  |
| 2016-11-11 | NVDA@2004-01-02 | NVDA | 0.08066 | 29.8% | 2.4042% | 11.7% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.12030 | -19.8% | 2.3836% | 11.6% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.03719 | 62.5% | -2.3258% | -11.3% |  |
| 2019-03-05 | ADMS@2014-04-10 | ADMS | -0.07017 | -32.8% | 2.3042% | 11.2% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.04641 | 46.3% | 2.1478% | 10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.62 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **69,540**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
