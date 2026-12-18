# r2_fs88_line_item_withdrawal__newneg_wc_h252

As __newneg_wc, new working-capital lines of the last 252 sessions (10-Ks after two absent 10-Ks).

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.10 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.13 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 29% / -6% |
| rank IC (1 session ahead), mean | -0.0070 |
| IC information ratio, annualised | -1.08 |
| IC t-stat (Newey-West, 10 lags) | -3.22 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0104 / -3.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.81 |
| Sharpe, net of the cost model ($100M) | 0.50 |
| annual return, net of 5 bps | 1.92% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.46% / 2.86% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.89 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.67 | 0.69 |
| residual Sharpe after momentum and reversal | 1.10 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 1.13 | 1.03 |
| rank IC x 100 | -0.70 | -0.32 |
| IC t-stat | -3.22 | -1.90 |
| P&L t-stat, gross, unsmoothed | 2.09 | 2.13 |
| Sharpe, gross, best-net half-life | 0.99 | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 0.75 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.99 | **1.10** | -0.00 | -0.08 | 0.01 |
| unsmoothed (h0) | 0.67 | 0.77 | -0.03 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.02 | -0.13 | 0.10 | -0.06 | -0.11 | 0.01 | 0.12 | -0.02 | 0.09 | 0.03 | 0.04 | 0.14 | 0.05 | -0.20 | 0.09 | 0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 0.67 | 1.24% | 0.35% | 2.8% |
| 2 | 0.48 | 0.67 | 1.26% | 0.30% | 2.4% |
| 5 | 0.49 | 0.68 | 1.30% | 0.29% | 2.3% |
| 10 | 0.53 | 0.71 | 1.37% | 0.28% | 2.3% |
| 20 | 0.60 | 0.78 | 1.53% | 0.28% | 2.2% |
| 40 | 0.73 | 0.92 | 1.80% | 0.27% | 2.1% |
| 60 | 0.80 | 0.99 | 1.92% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.70 | -0.71 | -0.71 | -0.71 | -0.68 | -0.69 | -0.71 | -0.71 | -0.71 | -0.72 | -0.71 | -0.69 | -0.70 | -0.69 | -0.67 | -0.67 | -0.66 | -0.66 | -0.65 | -0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -1.06 | 1.69 | 1.41 | 1.51 | 1.14 | 1.69 | 1.41 |
| 2015 | -1.10 | 1.16 | 0.86 | 0.70 | 0.37 | 1.16 | 0.86 |
| 2016 | -0.06 | -0.17 | -0.42 | 0.45 | 0.19 | -0.17 | -0.42 |
| 2017 | 0.05 | 0.97 | 0.74 | 0.40 | 0.12 | 0.97 | 0.74 |
| 2018 | -0.25 | 2.78 | 2.52 | 2.12 | 1.86 | 2.78 | 2.52 |
| 2019 | -0.39 | 0.20 | -0.00 | -0.48 | -0.69 | 0.20 | -0.00 |
| 2020 | -0.57 | 1.38 | 1.20 | 0.63 | 0.47 | 1.38 | 1.20 |
| 2021 | -2.25 | 1.36 | 1.18 | 1.37 | 1.17 | 1.36 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.99

- Top 1% of name-days: -2% of the gross P&L (29% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.13 (return a year 2.43% against 2.38%).
- Against the market: long side -0.46% a year (Sharpe -0.26), short side 2.86% (Sharpe 0.91; positive = its names lagged the market); long share -19%. Raw: long 4.92%, short -2.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.55% | 0.96 | 0.27 |
| mid | 25% | 0.59% | 0.35 | 0.27 |
| high | 10% | 0.24% | 0.20 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGS@2018-01-26 | AGS | 0.139% | 5.8% | 253 |
| AEGR@2010-10-22 | AEGR | 0.137% | 5.7% | 535 |
| ESPR@2013-06-26 | ESPR | 0.136% | 5.7% | 1762 |
| BWS@2004-01-02 | CAL | -0.131% | -5.5% | 1984 |
| SEDG@2015-03-26 | SEDG | -0.121% | -5.1% | 1449 |
| BOOT@2014-10-30 | BOOT | -0.115% | -4.8% | 1471 |
| MOXC@2016-11-15 | MOXC | 0.103% | 4.3% | 85 |
| CODX@2017-07-12 | CODX | -0.102% | -4.3% | 442 |
| MCRI@2004-01-02 | MCRI | -0.102% | -4.3% | 442 |
| ITCI@2014-01-31 | ITCI | -0.099% | -4.2% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00522 | 171.6% | -0.8955% | -3.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00502 | 168.1% | -0.8432% | -3.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00794 | 85.2% | -0.6763% | -2.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00505 | 130.0% | -0.6565% | -2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00546 | 120.1% | -0.6557% | -2.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00688 | 92.5% | -0.6363% | -2.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00557 | 108.0% | -0.6019% | -2.5% |  |
| 2014-02-18 | CRAY@2004-01-02 | CRAY | -0.04323 | -13.6% | 0.5883% | 2.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00756 | -75.5% | 0.5710% | 2.4% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | -0.00911 | 60.6% | -0.5525% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: -10% of the gross P&L (32% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.03% against 1.78%).
- Against the market: long side -0.88% a year (Sharpe -0.46), short side 2.69% (Sharpe 0.78; positive = its names lagged the market); long share -48%. Raw: long 4.50%, short -2.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.67% | 0.99 | 0.27 |
| mid | 2% | 0.03% | 0.02 | 0.28 |
| high | 5% | 0.08% | 0.07 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BWS@2004-01-02 | CAL | -0.218% | -12.2% | 1984 |
| PTCT@2013-06-20 | PTCT | -0.156% | -8.7% | 1826 |
| ITCI@2014-01-31 | ITCI | -0.140% | -7.8% | 1595 |
| CEVA@2004-01-02 | CEVA | -0.134% | -7.5% | 1984 |
| ESPR@2013-06-26 | ESPR | 0.132% | 7.4% | 1762 |
| AGS@2018-01-26 | AGS | 0.132% | 7.4% | 253 |
| BOOT@2014-10-30 | BOOT | -0.131% | -7.3% | 1471 |
| AIMT@2015-08-06 |  | -0.131% | -7.3% | 945 |
| SEDG@2015-03-26 | SEDG | -0.115% | -6.5% | 1449 |
| ATKR@2016-06-10 | ATKR | -0.115% | -6.5% | 1155 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00912 | 171.6% | -1.5641% | -8.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00924 | 98.0% | -0.9050% | -5.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00495 | 168.1% | -0.8329% | -4.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00700 | 108.0% | -0.7563% | -4.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00812 | 92.5% | -0.7507% | -4.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00622 | 120.1% | -0.7464% | -4.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00596 | 114.4% | -0.6811% | -3.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00794 | 85.2% | -0.6760% | -3.8% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | -0.00911 | 72.9% | -0.6640% | -3.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00783 | 84.4% | -0.6604% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.53 | -0.85 |

## Trials

Trials in this window, every evaluation counted: **50,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
