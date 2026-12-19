# r2_an1_rc_quiet_signed__h42

As main, DECAY over 42 sessions.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.04 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -227% / 17% / 5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.74 |
| IC t-stat (Newey-West, 10 lags) | 2.23 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.29 |
| residual Sharpe after momentum and reversal | 0.04 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.43 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 2.23 | 2.20 |
| P&L t-stat, gross, unsmoothed | 0.73 | 0.89 |
| Sharpe, gross, best-net half-life | 0.27 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.04** | 0.08 | 0.08 | 0.09 |
| unsmoothed (h0) | 0.24 | 0.17 | 0.07 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.06 | -0.03 | 0.01 | 0.06 | -0.03 | 0.22 | -0.22 | 0.08 | -0.01 | -0.15 | -0.06 | -0.00 | -0.01 | 0.08 | 0.14 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.24 | -1.43% | 1.70% | 13.5% |
| 2 | -0.63 | 0.07 | -1.31% | 1.20% | 9.5% |
| 5 | -0.57 | 0.04 | -1.13% | 0.96% | 7.6% |
| 10 | -0.48 | 0.07 | -0.88% | 0.77% | 6.1% |
| 20 | -0.35 | 0.15 | -0.59% | 0.59% | 4.7% |
| 40 | -0.23 | 0.22 | -0.36% | 0.45% | 3.6% |
| 60 | -0.14 | 0.27 | -0.22% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.06 | 0.06 | 0.07 | 0.08 | 0.08 | 0.07 | 0.06 | 0.07 | 0.06 | 0.10 | 0.09 | 0.07 | 0.05 | 0.03 | 0.03 | 0.05 | 0.03 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | -0.47 | -0.83 | 0.31 | -0.70 | -0.47 | -0.83 |
| 2013 | 0.39 | 2.00 | 1.46 | 2.64 | 1.48 | 2.00 | 1.46 |
| 2014 | 0.04 | 0.81 | 0.34 | 0.32 | -0.66 | 0.81 | 0.34 |
| 2015 | 0.17 | 1.66 | 1.19 | 1.51 | 0.47 | 1.66 | 1.19 |
| 2016 | 0.06 | -2.10 | -2.47 | -0.71 | -1.63 | -2.10 | -2.47 |
| 2017 | 0.04 | 1.45 | 0.94 | 0.85 | -0.11 | 1.45 | 0.94 |
| 2018 | -0.05 | -0.57 | -1.07 | -0.44 | -1.42 | -0.57 | -1.07 |
| 2019 | 0.05 | 0.72 | 0.21 | 0.33 | -0.51 | 0.72 | 0.21 |
| 2020 | -0.02 | -0.81 | -1.12 | -1.33 | -1.99 | -0.81 | -1.12 |
| 2021 | 0.42 | 2.11 | 1.71 | 0.31 | -0.54 | 2.11 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -227% of the gross P&L (17% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.52% against 0.43%).
- Against the market: long side 0.19% a year (Sharpe 0.15), short side 0.22% (Sharpe 0.16; positive = its names lagged the market); long share 46%. Raw: long 8.06%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.25% | 0.37 | 0.18 |
| mid | -5% | -0.02% | -0.02 | 0.33 |
| high | 48% | 0.20% | 0.20 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.082% | -19.3% | 2328 |
| AR@2013-10-10 | AR | 0.073% | 17.2% | 1117 |
| NVAX@2004-01-02 | NVAX | 0.069% | 16.1% | 453 |
| XEC@2004-01-02 |  | 0.067% | 15.7% | 2387 |
| HP@2004-01-02 | HP | -0.059% | -13.9% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.058% | 13.6% | 903 |
| W@2014-10-02 | W | -0.057% | -13.4% | 1499 |
| WLL@2004-01-02 | WLL | 0.053% | 12.4% | 1971 |
| AG@2010-12-15 | AG | -0.053% | -12.4% | 1447 |
| BBG@2004-12-10 | HPR | -0.047% | -10.9% | 1341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00644 | 199.7% | -1.2855% | -30.1% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00305 | 67.1% | 0.2047% | 4.8% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | -0.00390 | -44.7% | 0.1741% | 4.1% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00272 | 62.5% | 0.1703% | 4.0% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00362 | 44.1% | -0.1597% | -3.7% |  |
| 2020-10-05 | VIR@2019-10-11 | VIR | 0.00917 | 17.3% | 0.1591% | 3.7% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00325 | 48.9% | -0.1589% | -3.7% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.00669 | -23.7% | -0.1583% | -3.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00067 | 230.9% | -0.1558% | -3.6% |  |
| 2016-04-19 | AG@2010-12-15 | AG | -0.00967 | 15.8% | -0.1532% | -3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -207% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.68% against 0.52%).
- Against the market: long side 0.42% a year (Sharpe 0.22), short side 0.10% (Sharpe 0.05; positive = its names lagged the market); long share 81%. Raw: long 8.30%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.07% | -0.07 | 0.15 |
| mid | 61% | 0.31% | 0.21 | 0.32 |
| high | 54% | 0.28% | 0.18 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRC@2004-01-02 | RRC | -0.096% | -18.5% | 1473 |
| XEC@2004-01-02 |  | 0.073% | 14.1% | 1252 |
| HP@2004-01-02 | HP | -0.072% | -13.9% | 1658 |
| AEOS@2004-01-02 | AEO | 0.072% | 13.9% | 1355 |
| CLF@2004-01-02 | CLF | 0.071% | 13.8% | 655 |
| AMD@2004-01-02 | AMD | 0.070% | 13.5% | 514 |
| PBF@2012-12-13 | PBF | -0.070% | -13.5% | 762 |
| INFN@2007-06-07 | INFN | -0.070% | -13.5% | 835 |
| APA@2004-01-02 | APA | -0.069% | -13.3% | 1114 |
| WLL@2004-01-02 | WLL | 0.068% | 13.1% | 1027 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00361 | 199.7% | -0.7215% | -13.9% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | 0.00873 | 55.3% | 0.4824% | 9.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00498 | -82.8% | -0.4121% | -8.0% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00387 | 106.0% | 0.4099% | 7.9% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00707 | 54.5% | -0.3849% | -7.4% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.00638 | 57.4% | -0.3666% | -7.1% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.00592 | 59.3% | -0.3513% | -6.8% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00711 | 48.9% | -0.3480% | -6.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00255 | 130.4% | -0.3328% | -6.4% |  |
| 2014-12-09 | GDP@2004-01-02 | GDP | -0.00867 | 38.2% | -0.3309% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.13 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **86,949**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
