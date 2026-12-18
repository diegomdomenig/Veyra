# r2_fs29_cover_vs_bs_gap__dec_new

Decrease leg where the count did not fall inside the quarter (in-quarter change >= -0.1%): buybacks seen only after the quarter end; 1 / 0 for other filers.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.16 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.18 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 701% / 38% / 164% |
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.64 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0041 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.66% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.17 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.06 | -0.11 |
| residual Sharpe after momentum and reversal | 0.16 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.17 |
| rank IC x 100 | -0.26 | -0.33 |
| IC t-stat | -1.64 | -1.94 |
| P&L t-stat, gross, unsmoothed | -0.19 | -0.37 |
| Sharpe, gross, best-net half-life | 0.11 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.20 | **0.16** | -0.02 | 0.06 | 0.00 |
| unsmoothed (h0) | -0.06 | -0.08 | -0.03 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.07 | 0.04 | -0.02 | 0.08 | -0.03 | -0.03 | -0.09 | 0.03 | 0.02 | 0.04 | 0.13 | 0.07 | -0.04 | 0.04 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.06 | -2.69% | 2.21% | 17.6% |
| 2 | -0.71 | -0.14 | -2.83% | 2.04% | 16.2% |
| 5 | -0.33 | 0.20 | -1.23% | 1.69% | 13.5% |
| 10 | -0.19 | 0.19 | -0.67% | 1.09% | 8.6% |
| 20 | -0.12 | 0.11 | -0.38% | 0.47% | 3.7% |
| 40 | -0.19 | 0.03 | -0.54% | 0.38% | 3.0% |
| 60 | -0.31 | -0.08 | -0.81% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.29 | -0.34 | -0.31 | -0.35 | -0.34 | -0.33 | -0.35 | -0.24 | -0.29 | -0.39 | -0.41 | -0.35 | -0.44 | -0.43 | -0.43 | -0.41 | -0.42 | -0.51 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.10 | 0.02 | -0.46 | -0.21 | -0.77 | 0.19 | -0.08 |
| 2013 | -0.23 | -0.68 | -1.38 | -1.01 | -1.82 | -0.04 | -0.36 |
| 2014 | -0.18 | -0.85 | -1.53 | -1.21 | -2.02 | -0.94 | -1.25 |
| 2015 | -0.08 | 1.12 | 0.46 | 1.49 | 0.88 | 0.38 | 0.11 |
| 2016 | 0.07 | -0.44 | -1.07 | -0.16 | -1.08 | 1.65 | 1.33 |
| 2017 | -0.11 | -1.14 | -1.73 | -1.09 | -1.87 | 0.03 | -0.24 |
| 2018 | -0.24 | 0.05 | -0.47 | -0.18 | -0.85 | 0.64 | 0.44 |
| 2019 | -0.04 | 0.21 | -0.35 | 0.07 | -0.58 | 0.14 | -0.09 |
| 2020 | -0.91 | 0.40 | -0.01 | -0.16 | -0.55 | -0.88 | -1.04 |
| 2021 | 0.14 | 2.11 | 1.60 | 1.00 | 0.40 | 0.63 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.20

- Top 1% of name-days: 701% of the gross P&L (38% of the absolute contributions); top 10 names: 164%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.66% against 0.72%).
- Against the market: long side 1.11% a year (Sharpe 0.29), short side -0.36% (Sharpe -0.17; positive = its names lagged the market); long share 149%. Raw: long 8.94%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -293% | -2.11% | -0.87 | 0.34 |
| mid | 412% | 2.96% | 1.08 | 0.35 |
| high | -19% | -0.13% | -0.06 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.484% | 67.3% | 1264 |
| FRTA@2016-10-20 | FRTA | -0.367% | -50.9% | 368 |
| OCw@2006-10-23 | OC | 0.308% | 42.8% | 1738 |
| MOH@2004-01-02 | MOH | 0.300% | 41.7% | 1922 |
| TRGP@2010-12-07 | TRGP | 0.254% | 35.3% | 1956 |
| BKD@2005-11-22 | BKD | -0.231% | -32.1% | 1653 |
| GPRE@2006-03-15 | GPRE | -0.227% | -31.5% | 1532 |
| SAIC@2013-09-30 | SAIC | 0.225% | 31.2% | 1441 |
| GES@2004-01-02 | GES | 0.220% | 30.6% | 2039 |
| KFY@2004-01-02 | KFY | 0.211% | 29.3% | 2052 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.04953 | 39.3% | 1.9476% | 27.1% |  |
| 2020-02-06 | SAIC@2013-09-30 | SAIC | 0.34456 | 4.8% | 1.6682% | 23.2% |  |
| 2021-01-27 | FBC@2004-01-02 | FBC | 0.31044 | -5.1% | -1.5776% | -21.9% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.20851 | 7.5% | 1.5602% | 21.7% |  |
| 2018-08-02 | ESIO@2004-01-02 | ESIO | 0.06911 | 20.4% | 1.4094% | 19.6% |  |
| 2020-07-10 | SPAR@2004-01-02 | SHYF | 0.09144 | 14.1% | 1.2922% | 18.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01732 | 67.9% | -1.1757% | -16.4% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | 0.02556 | -43.2% | -1.1030% | -15.3% |  |
| 2020-01-31 | SAIC@2013-09-30 | SAIC | 0.36875 | -2.9% | -1.0847% | -15.1% |  |
| 2020-06-10 | GES@2004-01-02 | GES | 0.05158 | -20.0% | -1.0308% | -14.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -1501% of the gross P&L (39% of the absolute contributions); top 10 names: -539%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.30% against -0.23%).
- Against the market: long side 0.44% a year (Sharpe 0.11), short side -0.63% (Sharpe -0.28; positive = its names lagged the market); long share -237%. Raw: long 7.81%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1232% | -2.78% | -1.05 | 0.33 |
| mid | -1103% | 2.49% | 0.83 | 0.34 |
| high | -29% | 0.07% | 0.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.489% | -216.4% | 1041 |
| GES@2004-01-02 | GES | 0.367% | -162.2% | 1635 |
| BKD@2005-11-22 | BKD | -0.311% | 137.4% | 1338 |
| TRGP@2010-12-07 | TRGP | 0.305% | -134.9% | 1592 |
| FRTA@2016-10-20 | FRTA | -0.298% | 131.7% | 305 |
| OCw@2006-10-23 | OC | 0.241% | -106.7% | 1425 |
| GPRE@2006-03-15 | GPRE | -0.236% | 104.5% | 1244 |
| FBC@2004-01-02 | FBC | 0.229% | -101.1% | 1404 |
| MOH@2004-01-02 | MOH | 0.219% | -96.7% | 1595 |
| KFY@2004-01-02 | KFY | 0.215% | -95.0% | 1636 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.03512 | 57.2% | 2.0091% | -89.0% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.05017 | 39.3% | 1.9731% | -87.4% |  |
| 2012-05-02 | CEVA@2004-01-02 | CEVA | 0.08404 | -22.3% | -1.8721% | 82.9% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.24926 | 7.5% | 1.8651% | -82.6% |  |
| 2018-08-02 | ESIO@2004-01-02 | ESIO | 0.06967 | 20.4% | 1.4207% | -62.9% |  |
| 2014-07-23 | IDTI@2004-01-02 | IDTI | 0.14726 | -9.2% | -1.3519% | 59.9% |  |
| 2021-10-27 | SAIC@2013-09-30 | SAIC | 0.21521 | -5.4% | -1.1688% | 51.8% |  |
| 2020-02-06 | SAIC@2013-09-30 | SAIC | 0.23199 | 4.8% | 1.1232% | -49.7% |  |
| 2020-03-09 | GPRE@2006-03-15 | GPRE | 0.02531 | -43.2% | -1.0920% | 48.4% |  |
| 2020-01-31 | SAIC@2013-09-30 | SAIC | 0.36875 | -2.9% | -1.0847% | 48.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.12 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **11,944**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
