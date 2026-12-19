# r2_an1_rc_quiet_signed__hold21

As main, HOLD(x, k, 21) instead of the linear decay.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -334% / 18% / -27% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | 0.13 |
| residual Sharpe after momentum and reversal | -0.02 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.41 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 1.30 | 1.56 |
| P&L t-stat, gross, unsmoothed | 0.20 | 0.41 |
| Sharpe, gross, best-net half-life | 0.18 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **-0.02** | 0.07 | 0.07 | 0.06 |
| unsmoothed (h0) | 0.07 | 0.02 | 0.06 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | -0.03 | 0.01 | 0.05 | -0.03 | 0.19 | -0.18 | 0.06 | -0.02 | -0.14 | -0.05 | -0.01 | -0.00 | 0.08 | 0.11 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.07 | -2.64% | 2.57% | 20.4% |
| 2 | -0.83 | -0.09 | -2.18% | 1.70% | 13.5% |
| 5 | -0.71 | -0.05 | -1.68% | 1.31% | 10.4% |
| 10 | -0.58 | 0.01 | -1.22% | 1.00% | 7.9% |
| 20 | -0.41 | 0.10 | -0.77% | 0.71% | 5.6% |
| 40 | -0.30 | 0.14 | -0.52% | 0.51% | 4.0% |
| 60 | -0.21 | 0.18 | -0.37% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | 0.01 | 0.00 | -0.00 | 0.01 | 0.00 | -0.01 | 0.01 | 0.02 | 0.03 | 0.06 | 0.07 | 0.05 | 0.04 | 0.03 | 0.04 | 0.03 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | -0.53 | -0.78 | 0.63 | -0.43 | -0.53 | -0.78 |
| 2013 | 0.35 | 1.87 | 1.31 | 2.19 | 0.95 | 1.87 | 1.31 |
| 2014 | 0.14 | 0.92 | 0.41 | 0.13 | -1.04 | 0.92 | 0.41 |
| 2015 | 0.08 | 1.33 | 0.85 | 0.09 | -1.02 | 1.33 | 0.85 |
| 2016 | 0.00 | -2.04 | -2.43 | -0.38 | -1.46 | -2.04 | -2.43 |
| 2017 | 0.18 | 1.74 | 1.23 | 0.93 | -0.10 | 1.74 | 1.23 |
| 2018 | -0.05 | -0.57 | -1.04 | 0.04 | -1.06 | -0.57 | -1.04 |
| 2019 | -0.12 | 0.63 | 0.12 | -0.06 | -0.99 | 0.63 | 0.12 |
| 2020 | -0.12 | -1.01 | -1.34 | -1.56 | -2.29 | -1.01 | -1.34 |
| 2021 | 0.12 | 1.93 | 1.53 | -0.19 | -1.10 | 1.93 | 1.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: -334% of the gross P&L (18% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.51% against 0.31%).
- Against the market: long side 0.24% a year (Sharpe 0.18), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 83%. Raw: long 8.12%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.20% | 0.28 | 0.18 |
| mid | -33% | -0.10% | -0.08 | 0.33 |
| high | 70% | 0.22% | 0.20 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.171% | -54.7% | 2328 |
| AR@2013-10-10 | AR | 0.081% | 25.9% | 1117 |
| TNDM@2013-11-14 | TNDM | 0.068% | 21.8% | 903 |
| AG@2010-12-15 | AG | -0.064% | -20.3% | 1447 |
| XEC@2004-01-02 |  | 0.063% | 20.2% | 2387 |
| HP@2004-01-02 | HP | -0.057% | -18.1% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.056% | 18.0% | 453 |
| BBG@2004-12-10 | HPR | -0.054% | -17.1% | 1341 |
| W@2014-10-02 | W | -0.053% | -16.9% | 1499 |
| WLL@2004-01-02 | WLL | 0.046% | 14.6% | 1971 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.01211 | 199.7% | -2.4185% | -77.3% |  |
| 2020-10-05 | VIR@2019-10-11 | VIR | 0.01382 | 17.3% | 0.2396% | 7.7% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00407 | 48.9% | -0.1991% | -6.4% |  |
| 2014-11-05 | ENPH@2012-03-30 | ENPH | -0.00858 | -22.8% | 0.1954% | 6.2% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.00791 | -23.7% | -0.1870% | -6.0% |  |
| 2012-10-04 | AVII@2004-01-02 | SRPT | -0.01185 | -15.6% | 0.1848% | 5.9% |  |
| 2018-05-03 | FND@2017-04-27 | FND | -0.01306 | -13.9% | 0.1810% | 5.8% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00264 | 67.1% | 0.1774% | 5.7% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.00528 | -33.5% | 0.1772% | 5.7% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | -0.00392 | -44.7% | 0.1751% | 5.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -644% of the gross P&L (12% of the absolute contributions); top 10 names: 207%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.36% against 0.18%).
- Against the market: long side 0.25% a year (Sharpe 0.10), short side -0.06% (Sharpe -0.02; positive = its names lagged the market); long share 130%. Raw: long 8.13%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -88% | -0.16% | -0.11 | 0.15 |
| mid | 3% | 0.01% | 0.00 | 0.32 |
| high | 185% | 0.34% | 0.17 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.144% | -78.3% | 669 |
| RRC@2004-01-02 | RRC | -0.134% | -73.0% | 959 |
| ADS@2004-01-02 | ADS | 0.132% | 71.7% | 487 |
| EOG@2004-01-02 | EOG | 0.131% | 71.3% | 893 |
| AMD@2004-01-02 | AMD | 0.108% | 58.7% | 293 |
| ICPT@2012-10-11 | ICPT | -0.105% | -57.2% | 304 |
| JWN@2004-01-02 | JWN | 0.104% | 57.0% | 601 |
| RUN@2015-08-05 | RUN | 0.101% | 55.0% | 251 |
| LPI@2011-12-15 | LPI | 0.094% | 51.5% | 442 |
| CHK@2004-01-02 | CHK | 0.092% | 50.1% | 242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00583 | 199.7% | -1.1646% | -63.6% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.01416 | 55.3% | 0.7825% | 42.7% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.01074 | 57.4% | -0.6168% | -33.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00742 | -82.8% | -0.6148% | -33.6% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00550 | 106.0% | 0.5827% | 31.8% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00970 | 59.3% | -0.5752% | -31.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01061 | -53.9% | -0.5714% | -31.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00946 | 54.5% | -0.5150% | -28.1% |  |
| 2021-09-10 | APLS@2017-11-09 | APLS | 0.01338 | -37.2% | -0.4974% | -27.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00434 | 112.4% | 0.4882% | 26.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.10 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **86,963**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
