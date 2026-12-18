# r2_nw7_large_move_no_news_reversal__vsall_hold21_hiav

__vsall_hold21 where dollar volume of k is at least 1.5x its 63-session mean (heavy volume without news: PS42 reads these as information).

Family NW, catalogue idea NW7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.19** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.02 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.31 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 21% / -6% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.73 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0078 / 4.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 1.01% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 1.59% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.93 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.67 | 0.51 |
| residual Sharpe after momentum and reversal | 1.02 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.02 |
| rank IC x 100 | -0.10 | 0.16 |
| IC t-stat | -0.73 | 1.39 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.76 |
| Sharpe, gross, best-net half-life | 1.12 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.49 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.19 | **1.02** | -0.01 | 0.13 | 0.07 |
| unsmoothed (h0) | 0.67 | 0.33 | 0.04 | 0.32 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | -0.06 | 0.01 | 0.02 | 0.10 | -0.06 | -0.21 | 0.12 | -0.15 | 0.03 | 0.05 | 0.12 | 0.07 | 0.08 | 0.12 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.67 | -0.56% | 2.09% | 16.6% |
| 2 | 0.21 | 0.92 | 0.52% | 1.48% | 11.7% |
| 5 | 0.41 | 1.07 | 0.90% | 1.21% | 9.6% |
| 10 | 0.57 | 1.19 | 1.11% | 0.97% | 7.7% |
| 20 | 0.58 | 1.12 | 1.01% | 0.71% | 5.7% |
| 40 | 0.33 | 0.81 | 0.54% | 0.53% | 4.2% |
| 60 | 0.17 | 0.61 | 0.27% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.14 | -0.08 | -0.13 | -0.14 | -0.19 | -0.20 | -0.20 | -0.21 | -0.19 | -0.21 | -0.28 | -0.28 | -0.21 | -0.20 | -0.15 | -0.19 | -0.18 | -0.18 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 1.99 | 1.18 | 2.63 | 1.38 | 1.82 | 1.10 |
| 2013 | -0.48 | 0.41 | -0.38 | -0.39 | -1.72 | 0.26 | -0.41 |
| 2014 | -0.26 | 0.52 | -0.21 | -0.22 | -1.37 | 0.44 | -0.17 |
| 2015 | 0.05 | 2.30 | 1.56 | 1.52 | 0.52 | 2.32 | 1.70 |
| 2016 | -0.22 | -0.33 | -0.93 | -0.21 | -1.24 | 0.08 | -0.47 |
| 2017 | -0.28 | 0.63 | -0.01 | -1.13 | -2.17 | 0.91 | 0.37 |
| 2018 | -0.13 | 1.03 | 0.21 | 1.43 | 0.24 | 0.91 | 0.23 |
| 2019 | -0.34 | 2.01 | 1.43 | 0.49 | -0.38 | 2.09 | 1.57 |
| 2020 | 0.22 | 1.68 | 1.27 | 0.81 | 0.28 | 1.47 | 1.06 |
| 2021 | 0.72 | 1.62 | 1.08 | 1.81 | 1.02 | 1.01 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.19

- Top 1% of name-days: -1% of the gross P&L (21% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 2.46% against 2.33%).
- Against the market: long side 0.56% a year (Sharpe 0.41), short side 1.79% (Sharpe 1.19; positive = its names lagged the market); long share 24%. Raw: long 8.42%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.70% | 0.58 | 0.37 |
| mid | 43% | 1.01% | 0.85 | 0.35 |
| high | 27% | 0.63% | 0.68 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.096% | -4.1% | 1491 |
| ALLK@2018-07-19 | ALLK | 0.070% | 3.0% | 610 |
| SM@2004-01-02 | SM | -0.058% | -2.5% | 2307 |
| GME@2004-01-02 | GME | -0.057% | -2.5% | 2285 |
| SSW@2005-08-09 | ATCO | 0.055% | 2.4% | 2517 |
| MYOK@2015-10-29 |  | -0.053% | -2.3% | 797 |
| CIEN@2004-01-02 | CIEN | -0.052% | -2.2% | 2517 |
| RIG@2004-01-02 | RIG | 0.052% | 2.2% | 1950 |
| ICPT@2012-10-11 | ICPT | 0.051% | 2.2% | 2014 |
| BE@2018-07-25 | BE | -0.050% | -2.2% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00515 | 110.5% | 0.5689% | 2.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00425 | 95.2% | -0.4050% | -1.7% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00476 | 62.4% | 0.2969% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00220 | 134.8% | -0.2961% | -1.3% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00510 | 57.2% | -0.2917% | -1.3% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00795 | 36.2% | 0.2880% | 1.2% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00454 | -62.9% | 0.2856% | 1.2% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.00797 | 34.8% | -0.2778% | -1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00230 | 109.7% | -0.2521% | -1.1% |  |
| 2016-05-20 | IOC@2004-09-08 | IOC | 0.00620 | 37.7% | 0.2334% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -96% of the gross P&L (28% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.23% against 1.78%).
- Against the market: long side 0.12% a year (Sharpe 0.07), short side 1.69% (Sharpe 0.79; positive = its names lagged the market); long share 6%. Raw: long 7.97%, short -6.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.36% | 0.22 | 0.38 |
| mid | 38% | 0.69% | 0.44 | 0.35 |
| high | 41% | 0.74% | 0.64 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.136% | -7.6% | 1491 |
| ITCI@2014-01-31 | ITCI | -0.106% | -6.0% | 1595 |
| MYOK@2015-10-29 |  | -0.093% | -5.2% | 797 |
| SGMO@2004-01-02 | SGMO | 0.071% | 4.0% | 1890 |
| MSTR@2004-01-02 | MSTR | -0.070% | -3.9% | 2517 |
| SIG@2004-11-16 | SIG | -0.065% | -3.7% | 2517 |
| CIEN@2004-01-02 | CIEN | -0.063% | -3.6% | 2517 |
| PBF@2012-12-13 | PBF | -0.063% | -3.5% | 1974 |
| VHC@2007-12-26 | VHC | 0.061% | 3.4% | 857 |
| SSW@2005-08-09 | ATCO | 0.060% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00505 | 193.5% | -0.9770% | -5.5% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.01107 | 58.6% | -0.6486% | -3.6% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00919 | 65.4% | -0.6011% | -3.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00576 | 95.2% | -0.5488% | -3.1% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | -0.01159 | 47.1% | -0.5464% | -3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00265 | 172.2% | -0.4557% | -2.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00396 | 110.5% | 0.4372% | 2.5% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.01254 | 33.8% | -0.4240% | -2.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.01174 | 36.0% | -0.4222% | -2.4% |  |
| 2020-05-14 | CTMX@2015-10-08 | CTMX | -0.01157 | -36.1% | 0.4174% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.08 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **55,134**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
