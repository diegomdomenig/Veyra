# r2_an1_rc_quiet_signed__nbw

As main with x / sqrt(1 + NB[k]) (NB: distinct brokers over the last 252 sessions).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.11 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -151% / 17% / -36% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.44 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.30 | 0.40 |
| residual Sharpe after momentum and reversal | 0.11 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.57 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 1.79 | 2.30 |
| P&L t-stat, gross, unsmoothed | 0.88 | 1.27 |
| Sharpe, gross, best-net half-life | 0.32 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.11** | 0.07 | 0.08 | 0.07 |
| unsmoothed (h0) | 0.30 | 0.31 | 0.05 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.07 | -0.04 | 0.02 | 0.05 | -0.01 | 0.18 | -0.20 | 0.05 | -0.02 | -0.12 | -0.05 | -0.00 | -0.00 | 0.07 | 0.10 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.30 | -2.49% | 3.15% | 25.0% |
| 2 | -0.67 | 0.16 | -1.83% | 2.00% | 15.9% |
| 5 | -0.55 | 0.15 | -1.34% | 1.46% | 11.6% |
| 10 | -0.44 | 0.18 | -0.93% | 1.06% | 8.4% |
| 20 | -0.28 | 0.25 | -0.51% | 0.74% | 5.9% |
| 40 | -0.18 | 0.28 | -0.30% | 0.53% | 4.2% |
| 60 | -0.10 | 0.32 | -0.17% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.08 | 0.08 | 0.04 | 0.04 | 0.03 | 0.04 | 0.04 | 0.02 | 0.05 | 0.05 | 0.04 | 0.02 | 0.03 | 0.05 | 0.07 | 0.04 | 0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.23 | -0.53 | 1.65 | 0.34 | -0.23 | -0.53 |
| 2013 | 0.47 | 2.13 | 1.58 | 2.96 | 1.52 | 2.13 | 1.58 |
| 2014 | 0.14 | 0.94 | 0.44 | 0.65 | -0.73 | 0.94 | 0.44 |
| 2015 | 0.06 | 1.69 | 1.20 | 1.23 | -0.06 | 1.69 | 1.20 |
| 2016 | -0.07 | -1.86 | -2.28 | 0.46 | -0.73 | -1.86 | -2.28 |
| 2017 | 0.18 | 2.06 | 1.53 | 0.75 | -0.45 | 2.06 | 1.53 |
| 2018 | 0.09 | -0.82 | -1.32 | -1.20 | -2.47 | -0.82 | -1.32 |
| 2019 | -0.05 | 0.95 | 0.43 | -0.21 | -1.29 | 0.95 | 0.43 |
| 2020 | -0.15 | -1.08 | -1.40 | -1.36 | -2.08 | -1.08 | -1.40 |
| 2021 | 0.21 | 1.69 | 1.28 | -0.04 | -1.10 | 1.69 | 1.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -151% of the gross P&L (17% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.69% against 0.53%).
- Against the market: long side 0.19% a year (Sharpe 0.16), short side 0.32% (Sharpe 0.23; positive = its names lagged the market); long share 37%. Raw: long 8.07%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.30% | 0.36 | 0.22 |
| mid | -8% | -0.04% | -0.04 | 0.35 |
| high | 53% | 0.28% | 0.30 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.148% | -27.6% | 2328 |
| BRY@2018-07-26 | BRY | -0.069% | -12.9% | 37 |
| AR@2013-10-10 | AR | 0.063% | 11.7% | 1117 |
| NVAX@2004-01-02 | NVAX | 0.062% | 11.6% | 453 |
| TNDM@2013-11-14 | TNDM | 0.061% | 11.4% | 903 |
| YELL@2004-01-02 | YRCW | -0.059% | -11.0% | 1386 |
| AG@2010-12-15 | AG | -0.055% | -10.2% | 1447 |
| ESPR@2013-06-26 | ESPR | 0.051% | 9.6% | 1750 |
| HP@2004-01-02 | HP | -0.051% | -9.5% | 2517 |
| TNK@2007-12-13 | TNK | -0.049% | -9.1% | 733 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00994 | 199.7% | -1.9862% | -37.2% |  |
| 2013-07-09 | YELL@2004-01-02 | YRCW | 0.01656 | 13.7% | 0.2268% | 4.2% |  |
| 2018-07-25 | YEXT@2017-04-13 | YEXT | -0.01103 | 19.6% | -0.2165% | -4.1% |  |
| 2015-11-06 | ZSPH@2014-06-18 | ZSPH | -0.00495 | 40.6% | -0.2013% | -3.8% |  |
| 2014-11-05 | ENPH@2012-03-30 | ENPH | -0.00862 | -22.8% | 0.1962% | 3.7% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.00388 | 48.9% | -0.1901% | -3.6% |  |
| 2020-10-01 | AEL@2004-01-02 | AEL | -0.00431 | 44.1% | -0.1898% | -3.6% |  |
| 2020-10-05 | VIR@2019-10-11 | VIR | 0.01039 | 17.3% | 0.1802% | 3.4% |  |
| 2013-08-09 | YELL@2004-01-02 | YRCW | 0.00899 | -19.8% | -0.1782% | -3.3% |  |
| 2014-12-17 | DRIV@2004-01-02 | DRIV | 0.00414 | 42.8% | 0.1772% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -49% of the gross P&L (13% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.14% against 0.91%).
- Against the market: long side 0.81% a year (Sharpe 0.35), short side 0.10% (Sharpe 0.04; positive = its names lagged the market); long share 89%. Raw: long 8.70%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.10% | -0.05 | 0.19 |
| mid | 85% | 0.77% | 0.36 | 0.34 |
| high | 25% | 0.23% | 0.12 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | 0.132% | 14.5% | 251 |
| X@2004-01-02 | X | -0.127% | -14.0% | 884 |
| MTSC@2004-01-02 | MTSC | -0.111% | -12.2% | 21 |
| RRC@2004-01-02 | RRC | -0.110% | -12.2% | 959 |
| WLL@2004-01-02 | WLL | 0.104% | 11.4% | 698 |
| INFN@2007-06-07 | INFN | -0.095% | -10.5% | 478 |
| APA@2004-01-02 | APA | -0.090% | -9.9% | 669 |
| TNK@2007-12-13 | TNK | -0.087% | -9.6% | 169 |
| APPN@2017-05-25 | APPN | 0.086% | 9.5% | 87 |
| NOI@2004-01-02 | NOV | 0.083% | 9.2% | 780 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01486 | 59.3% | -0.8816% | -9.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00671 | 130.4% | -0.8758% | -9.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00419 | 199.7% | -0.8366% | -9.2% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01275 | -59.5% | -0.7588% | -8.4% |  |
| 2020-03-16 | MTSC@2004-01-02 | MTSC | 0.02638 | -24.3% | -0.6415% | -7.1% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01671 | 35.4% | -0.5917% | -6.5% |  |
| 2020-03-12 | MTSC@2004-01-02 | MTSC | 0.02963 | -19.4% | -0.5739% | -6.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00501 | 112.4% | 0.5628% | 6.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01017 | 54.5% | -0.5539% | -6.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00657 | -82.8% | -0.5442% | -6.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.16 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **88,251**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
