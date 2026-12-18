# r2_sh26_svr_deretailed_proxy__vwx

SH26: directional off-exchange shorting net of retail facilitation; dsv = residual of a daily cross-sectional regression among members of q* (FINRA logit short ratio minus its daily median) on the day's off-exchange share, log trade size, log price, |industry-relative return| / sigma, max(industry-relative return, 0) / sigma and log volume against its 63-session normal, plus 2-digit SIC dummies (day-d inputs only); raw = -M_w(Z_63(dsv)), Z_63 against the stock's previous 63 sessions (sd floored at its 20th percentile across members, clipped to +-5); w = 10 unless stated; FINRA files and bars through t-1; w = 10, days weighted by TV, the earnings-reaction days (five sessions from each release) blanked (both helped).

Family SH, catalogue idea SH26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.25 / 1.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.95 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.44 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.97 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.05 | 0.97 |
| residual Sharpe after momentum and reversal | 1.02 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.25 | 1.16 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 1.95 | 1.93 |
| P&L t-stat, gross, unsmoothed | 3.17 | 2.99 |
| Sharpe, gross, best-net half-life | 0.67 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.05 | **1.02** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.05 | 1.02 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.08 | -0.05 | 0.07 | -0.21 | 0.06 | -0.19 | 0.03 | 0.07 | -0.06 | -0.01 | -0.01 | -0.01 | -0.00 | 0.12 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.44 | 1.05 | -2.71% | 3.62% | 28.7% |
| 2 | -1.55 | 0.85 | -1.64% | 2.29% | 18.1% |
| 5 | -0.86 | 0.69 | -0.92% | 1.42% | 11.3% |
| 10 | -0.55 | 0.70 | -0.61% | 1.15% | 9.1% |
| 20 | -0.36 | 0.65 | -0.43% | 0.95% | 7.6% |
| 40 | -0.12 | 0.70 | -0.16% | 0.81% | 6.4% |
| 60 | -0.04 | 0.67 | -0.05% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.04 | 0.07 | 0.07 | 0.07 | 0.08 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.07 | 0.10 | 0.07 | 0.09 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.97 | -1.92 | 1.97 | -1.92 | 0.79 | -0.11 |
| 2013 | 0.42 | 2.21 | -2.26 | 2.21 | -2.26 | 0.62 | -0.24 |
| 2014 | 0.51 | 3.32 | -0.76 | 3.32 | -0.76 | 2.63 | 1.76 |
| 2015 | 0.47 | 2.25 | -1.44 | 2.25 | -1.44 | 1.13 | 0.31 |
| 2016 | -0.06 | 0.70 | -2.91 | 0.70 | -2.91 | -0.47 | -1.23 |
| 2017 | 0.18 | 1.80 | -2.34 | 1.80 | -2.34 | 1.49 | 0.57 |
| 2018 | -0.26 | 0.41 | -3.20 | 0.41 | -3.20 | 0.34 | -0.50 |
| 2019 | -0.22 | -1.63 | -5.01 | -1.63 | -5.01 | 1.24 | 0.52 |
| 2020 | 0.11 | 1.35 | -0.99 | 1.35 | -0.99 | 0.29 | -0.18 |
| 2021 | -0.15 | -1.07 | -4.35 | -1.07 | -4.35 | -0.14 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.05

- Top 1% of name-days: 19% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.25 (return a year 1.33% against 1.16%).
- Against the market: long side 0.90% a year (Sharpe 1.07), short side 0.24% (Sharpe 0.29; positive = its names lagged the market); long share 79%. Raw: long 8.78%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.43% | 0.55 | 0.33 |
| mid | 33% | 0.38% | 0.52 | 0.33 |
| high | 30% | 0.35% | 0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.048% | -4.1% | 1338 |
| FOSL@2004-01-02 | FOSL | 0.042% | 3.6% | 1853 |
| MGNX@2013-10-10 | MGNX | -0.041% | -3.5% | 1482 |
| ICPT@2012-10-11 | ICPT | 0.039% | 3.3% | 1719 |
| GME@2004-01-02 | GME | 0.038% | 3.3% | 1946 |
| HP@2004-01-02 | HP | 0.037% | 3.2% | 2197 |
| IIVI@2004-01-02 | IIVI | 0.036% | 3.1% | 2197 |
| CTMX@2015-10-08 | CTMX | -0.035% | -3.0% | 790 |
| ZONA@2004-01-02 | RPRX | 0.032% | 2.8% | 550 |
| CD@2004-01-02 | CAR | -0.032% | -2.7% | 2196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00144 | 230.9% | -0.3333% | -2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2133% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00178 | 114.4% | 0.2041% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00174 | 112.2% | -0.1954% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00107 | 146.0% | -0.1568% | -1.4% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00201 | -67.2% | -0.1351% | -1.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00112 | 119.6% | -0.1337% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00076 | 171.6% | -0.1311% | -1.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00176 | -74.4% | -0.1306% | -1.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00235 | -54.0% | -0.1269% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.18 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **65,298**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
