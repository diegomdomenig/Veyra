# r2_an1_rc_quiet_signed__rank

As main with the rank transform.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.06 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -207% / 18% / -8% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.66 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.18% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.34 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.34 |
| residual Sharpe after momentum and reversal | 0.06 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.40 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 1.66 | 2.05 |
| P&L t-stat, gross, unsmoothed | 0.72 | 1.09 |
| Sharpe, gross, best-net half-life | 0.27 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.27 | **0.06** | 0.08 | 0.07 | 0.07 |
| unsmoothed (h0) | 0.24 | 0.26 | 0.05 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | -0.02 | 0.02 | 0.06 | -0.02 | 0.21 | -0.20 | 0.08 | -0.02 | -0.14 | -0.06 | -0.02 | -0.01 | 0.08 | 0.12 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | 0.24 | -2.75% | 3.21% | 25.4% |
| 2 | -0.80 | 0.06 | -2.13% | 2.03% | 16.1% |
| 5 | -0.71 | 0.02 | -1.68% | 1.48% | 11.7% |
| 10 | -0.58 | 0.06 | -1.20% | 1.08% | 8.5% |
| 20 | -0.38 | 0.17 | -0.69% | 0.75% | 5.9% |
| 40 | -0.25 | 0.22 | -0.42% | 0.53% | 4.2% |
| 60 | -0.16 | 0.27 | -0.27% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.06 | 0.04 | 0.02 | 0.04 | 0.04 | 0.03 | 0.02 | -0.01 | 0.02 | 0.01 | 0.05 | 0.03 | 0.03 | 0.06 | 0.04 | 0.03 | 0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.35 | -0.70 | 1.01 | -0.40 | -0.35 | -0.70 |
| 2013 | 0.47 | 2.22 | 1.66 | 2.86 | 1.38 | 2.22 | 1.66 |
| 2014 | 0.11 | 0.69 | 0.18 | 0.72 | -0.71 | 0.69 | 0.18 |
| 2015 | 0.09 | 1.59 | 1.10 | 1.19 | -0.15 | 1.59 | 1.10 |
| 2016 | 0.00 | -1.83 | -2.25 | 0.44 | -0.82 | -1.83 | -2.25 |
| 2017 | 0.12 | 1.89 | 1.35 | 0.97 | -0.27 | 1.89 | 1.35 |
| 2018 | 0.08 | -0.48 | -0.95 | -0.61 | -1.97 | -0.48 | -0.95 |
| 2019 | -0.02 | 0.68 | 0.15 | -0.34 | -1.43 | 0.68 | 0.15 |
| 2020 | -0.14 | -1.23 | -1.57 | -1.45 | -2.26 | -1.23 | -1.57 |
| 2021 | 0.15 | 1.75 | 1.34 | -0.58 | -1.67 | 1.75 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.27

- Top 1% of name-days: -207% of the gross P&L (18% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.57% against 0.44%).
- Against the market: long side 0.23% a year (Sharpe 0.18), short side 0.18% (Sharpe 0.12; positive = its names lagged the market); long share 56%. Raw: long 8.11%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.22% | 0.30 | 0.18 |
| mid | -1% | -0.00% | -0.00 | 0.33 |
| high | 52% | 0.23% | 0.21 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.113% | -25.6% | 2328 |
| TNDM@2013-11-14 | TNDM | 0.066% | 14.9% | 903 |
| BRY@2018-07-26 | BRY | -0.065% | -14.7% | 37 |
| AR@2013-10-10 | AR | 0.065% | 14.6% | 1117 |
| NVAX@2004-01-02 | NVAX | 0.064% | 14.4% | 453 |
| XEC@2004-01-02 |  | 0.059% | 13.3% | 2387 |
| HP@2004-01-02 | HP | -0.058% | -13.2% | 2517 |
| AG@2010-12-15 | AG | -0.049% | -11.2% | 1447 |
| BBG@2004-12-10 | HPR | -0.048% | -10.9% | 1341 |
| WLL@2004-01-02 | WLL | 0.047% | 10.5% | 1971 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00767 | 199.7% | -1.5323% | -34.7% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.01188 | -23.7% | -0.2809% | -6.4% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00445 | 48.9% | -0.2180% | -4.9% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.00644 | -33.5% | 0.2161% | 4.9% |  |
| 2013-07-09 | YELL@2004-01-02 | YRCW | 0.01413 | 13.7% | 0.1935% | 4.4% |  |
| 2014-11-05 | ENPH@2012-03-30 | ENPH | -0.00838 | -22.8% | 0.1907% | 4.3% |  |
| 2018-05-03 | FND@2017-04-27 | FND | -0.01286 | -13.9% | 0.1783% | 4.0% |  |
| 2020-10-05 | VIR@2019-10-11 | VIR | 0.01015 | 17.3% | 0.1760% | 4.0% |  |
| 2020-08-13 | NBR@2004-01-02 | NBR | 0.01022 | -16.7% | -0.1708% | -3.9% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00377 | 44.1% | -0.1661% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -131% of the gross P&L (12% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.86% against 0.71%).
- Against the market: long side 0.66% a year (Sharpe 0.27), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 92%. Raw: long 8.54%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.26% | -0.17 | 0.15 |
| mid | 100% | 0.71% | 0.35 | 0.32 |
| high | 37% | 0.26% | 0.13 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRC@2004-01-02 | RRC | -0.135% | -19.1% | 959 |
| X@2004-01-02 | X | -0.108% | -15.3% | 884 |
| RUN@2015-08-05 | RUN | 0.103% | 14.6% | 251 |
| INFN@2007-06-07 | INFN | -0.103% | -14.5% | 478 |
| NOI@2004-01-02 | NOV | 0.099% | 14.0% | 780 |
| APA@2004-01-02 | APA | -0.098% | -13.8% | 669 |
| LPI@2011-12-15 | LPI | 0.095% | 13.4% | 442 |
| EOG@2004-01-02 | EOG | 0.094% | 13.3% | 893 |
| CREE@2004-01-02 | WOLF | -0.092% | -13.0% | 664 |
| SM@2004-01-02 | SM | -0.092% | -13.0% | 732 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01304 | 59.3% | -0.7734% | -10.9% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01226 | -59.5% | -0.7298% | -10.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00320 | 199.7% | -0.6400% | -9.1% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.01108 | 57.4% | -0.6360% | -9.0% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01158 | -53.9% | -0.6238% | -8.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00554 | 112.4% | 0.6222% | 8.8% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.01856 | -33.5% | 0.6222% | 8.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00556 | 106.0% | 0.5889% | 8.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00440 | 130.4% | -0.5739% | -8.1% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01580 | 35.4% | -0.5596% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.16 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **87,047**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
