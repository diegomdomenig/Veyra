# r2_an1_rc_quiet_signed__pre

As main, items known at the open of k only (PRE and LATE slots).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -237% / 18% / -23% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.13 | 0.27 |
| residual Sharpe after momentum and reversal | 0.01 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.34 |
| rank IC x 100 | 0.06 | 0.06 |
| IC t-stat | 1.37 | 1.37 |
| P&L t-stat, gross, unsmoothed | 0.39 | 0.85 |
| Sharpe, gross, best-net half-life | 0.24 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.01** | 0.08 | 0.07 | 0.08 |
| unsmoothed (h0) | 0.13 | 0.11 | 0.06 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.06 | -0.03 | 0.02 | 0.06 | -0.03 | 0.21 | -0.22 | 0.06 | -0.01 | -0.12 | -0.06 | -0.02 | -0.01 | 0.07 | 0.13 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.13 | -3.04% | 3.20% | 25.4% |
| 2 | -0.73 | 0.06 | -2.09% | 2.01% | 16.0% |
| 5 | -0.61 | 0.06 | -1.55% | 1.46% | 11.6% |
| 10 | -0.49 | 0.10 | -1.08% | 1.07% | 8.5% |
| 20 | -0.36 | 0.16 | -0.68% | 0.74% | 5.9% |
| 40 | -0.28 | 0.19 | -0.47% | 0.53% | 4.2% |
| 60 | -0.20 | 0.24 | -0.32% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.04 | 0.01 | 0.02 | 0.03 | 0.02 | 0.04 | 0.04 | 0.05 | 0.06 | 0.04 | 0.03 | -0.00 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -0.05 | -0.57 | 0.48 | -0.74 | -0.05 | -0.57 |
| 2013 | 0.24 | 1.22 | 0.66 | 1.24 | -0.07 | 1.22 | 0.66 |
| 2014 | 0.07 | 0.69 | 0.23 | 0.07 | -1.22 | 0.69 | 0.23 |
| 2015 | 0.06 | 1.65 | 1.16 | 1.19 | -0.09 | 1.65 | 1.16 |
| 2016 | -0.12 | -1.76 | -2.18 | 0.41 | -0.76 | -1.76 | -2.18 |
| 2017 | 0.15 | 1.64 | 1.13 | 1.03 | -0.22 | 1.64 | 1.13 |
| 2018 | 0.07 | -0.02 | -0.50 | 0.16 | -1.15 | -0.02 | -0.50 |
| 2019 | -0.01 | 0.74 | 0.24 | -0.24 | -1.31 | 0.74 | 0.24 |
| 2020 | -0.00 | -1.51 | -1.83 | -1.22 | -1.93 | -1.51 | -1.83 |
| 2021 | 0.18 | 1.69 | 1.28 | -0.45 | -1.47 | 1.69 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: -237% of the gross P&L (18% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.35% against 0.38%).
- Against the market: long side 0.26% a year (Sharpe 0.19), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 72%. Raw: long 8.13%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.14% | 0.19 | 0.17 |
| mid | 27% | 0.10% | 0.10 | 0.33 |
| high | 36% | 0.14% | 0.12 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AR@2013-10-10 | AR | 0.073% | 19.4% | 849 |
| W@2014-10-02 | W | -0.067% | -17.7% | 1499 |
| TNDM@2013-11-14 | TNDM | 0.063% | 16.8% | 903 |
| BBG@2004-12-10 | HPR | -0.057% | -15.2% | 1341 |
| BRY@2018-07-26 | BRY | -0.057% | -15.2% | 37 |
| WLL@2004-01-02 | WLL | 0.057% | 15.1% | 1971 |
| NVAX@2004-01-02 | NVAX | 0.056% | 14.9% | 453 |
| RRC@2004-01-02 | RRC | -0.055% | -14.6% | 2290 |
| HP@2004-01-02 | HP | -0.051% | -13.6% | 2517 |
| YELL@2004-01-02 | YRCW | -0.051% | -13.5% | 1386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.01245 | -23.7% | -0.2944% | -7.8% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00520 | 48.9% | -0.2547% | -6.8% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.00702 | -33.5% | 0.2352% | 6.2% |  |
| 2021-02-18 | SM@2004-01-02 | SM | 0.00989 | -21.1% | -0.2083% | -5.5% |  |
| 2013-02-28 | GRPN@2011-11-04 | GRPN | 0.00855 | -24.3% | -0.2077% | -5.5% |  |
| 2014-11-05 | ENPH@2012-03-30 | ENPH | -0.00896 | -22.8% | 0.2039% | 5.4% |  |
| 2013-07-09 | YELL@2004-01-02 | YRCW | 0.01477 | 13.7% | 0.2023% | 5.4% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00452 | 44.1% | -0.1991% | -5.3% |  |
| 2018-05-03 | FND@2017-04-27 | FND | -0.01417 | -13.9% | 0.1963% | 5.2% |  |
| 2021-07-06 | MFS@2016-03-04 | WBT | -0.02353 | 7.9% | -0.1868% | -5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -235% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.52% against 0.41%).
- Against the market: long side 0.63% a year (Sharpe 0.24), short side -0.22% (Sharpe -0.08; positive = its names lagged the market); long share 152%. Raw: long 8.51%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -54% | -0.22% | -0.14 | 0.14 |
| mid | 159% | 0.65% | 0.30 | 0.32 |
| high | -5% | -0.02% | -0.01 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRC@2004-01-02 | RRC | -0.143% | -35.2% | 905 |
| ADS@2004-01-02 | ADS | 0.123% | 30.2% | 445 |
| EQT@2004-01-02 | EQT | -0.108% | -26.6% | 418 |
| EOG@2004-01-02 | EOG | 0.106% | 26.1% | 841 |
| SPN@2004-01-02 | SPN | -0.103% | -25.3% | 601 |
| LPI@2011-12-15 | LPI | 0.101% | 24.9% | 379 |
| AMD@2004-01-02 | AMD | 0.101% | 24.8% | 293 |
| APA@2004-01-02 | APA | -0.101% | -24.8% | 593 |
| INFN@2007-06-07 | INFN | -0.100% | -24.7% | 457 |
| MOS@2004-10-25 | MOS | 0.098% | 24.1% | 866 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01491 | 59.3% | -0.8843% | -21.7% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01514 | -53.9% | -0.8154% | -20.0% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.01316 | 57.4% | -0.7558% | -18.6% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01253 | -59.5% | -0.7457% | -18.3% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.02156 | -33.5% | 0.7228% | 17.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00542 | 130.4% | -0.7073% | -17.4% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01974 | 35.4% | -0.6988% | -17.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00599 | 112.4% | 0.6731% | 16.5% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.01095 | 55.3% | 0.6051% | 14.9% |  |
| 2020-11-09 | PLAY@2014-10-10 | PLAY | 0.01814 | 33.3% | 0.6042% | 14.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.17 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **88,265**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
