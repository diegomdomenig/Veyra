# r2_in5_buy_breadth__w60

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; score NB / sqrt(ROSTER + 1) where NB >= 2; W = 60 sessions (variant a).

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.09 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.01 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -567% / 24% / -43% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.50% / -0.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.18 | 0.05 |
| residual Sharpe after momentum and reversal | -0.09 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.14 |
| rank IC x 100 | 0.40 | 0.01 |
| IC t-stat | 2.53 | 0.08 |
| P&L t-stat, gross, unsmoothed | -0.54 | 0.15 |
| Sharpe, gross, best-net half-life | -0.24 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.18 | **-0.09** | -0.22 | 0.05 | 0.22 |
| unsmoothed (h0) | -0.18 | -0.09 | -0.22 | 0.05 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.19 | -0.16 | -0.09 | 0.05 | -0.01 | -0.51 | -0.07 | -0.35 | -0.05 | 0.33 | 0.40 | 0.32 | 0.41 | -0.22 | 0.44 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | -0.18 | -1.43% | 0.79% | 6.3% |
| 2 | -0.66 | -0.27 | -1.45% | 0.59% | 4.7% |
| 5 | -0.62 | -0.28 | -1.39% | 0.52% | 4.1% |
| 10 | -0.59 | -0.27 | -1.31% | 0.46% | 3.7% |
| 20 | -0.56 | -0.26 | -1.23% | 0.41% | 3.2% |
| 40 | -0.53 | -0.25 | -1.14% | 0.35% | 2.8% |
| 60 | -0.51 | -0.24 | -1.08% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.38 | 0.35 | 0.35 | 0.37 | 0.38 | 0.39 | 0.39 | 0.42 | 0.40 | 0.41 | 0.41 | 0.44 | 0.45 | 0.45 | 0.44 | 0.40 | 0.40 | 0.39 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | -0.30 | -0.90 | -0.30 | -0.90 | 0.25 | -0.10 |
| 2013 | 0.63 | 0.72 | 0.14 | 0.72 | 0.14 | 0.09 | -0.25 |
| 2014 | 0.72 | -0.69 | -1.22 | -0.69 | -1.22 | -1.44 | -1.78 |
| 2015 | 0.28 | -1.62 | -2.01 | -1.62 | -2.01 | -1.41 | -1.64 |
| 2016 | -0.45 | 1.19 | 0.71 | 1.19 | 0.71 | 1.44 | 1.17 |
| 2017 | 0.57 | 0.62 | 0.07 | 0.62 | 0.07 | -0.17 | -0.50 |
| 2018 | 0.41 | -0.52 | -1.03 | -0.52 | -1.03 | -0.50 | -0.81 |
| 2019 | 0.91 | 1.02 | 0.57 | 1.02 | 0.57 | 0.99 | 0.74 |
| 2020 | 0.53 | -0.45 | -0.84 | -0.45 | -0.84 | -0.88 | -1.09 |
| 2021 | 0.30 | -1.12 | -1.56 | -1.12 | -1.56 | -0.37 | -0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.18

- Top 1% of name-days: -567% of the gross P&L (24% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against -0.39%).
- Against the market: long side -0.27% a year (Sharpe -0.09), short side -0.13% (Sharpe -0.08; positive = its names lagged the market); long share 67%. Raw: long 7.61%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -51% | 0.20% | 0.15 | 0.38 |
| mid | 22% | -0.08% | -0.06 | 0.33 |
| high | 130% | -0.51% | -0.47 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.124% | -31.6% | 2517 |
| MWK@2019-06-12 | ATER | -0.121% | 31.0% | 169 |
| AXSM@2015-11-19 | AXSM | 0.104% | -26.6% | 695 |
| ENPH@2012-03-30 | ENPH | 0.087% | -22.2% | 989 |
| REXX@2007-07-25 | REXX | -0.084% | 21.5% | 839 |
| AAVL@2014-07-31 | ADVM | -0.073% | 18.6% | 650 |
| VSTO@2015-02-10 | VSTO | 0.072% | -18.5% | 1491 |
| CWH@2016-10-07 | CWH | 0.065% | -16.6% | 1070 |
| UNT@2004-01-02 | UNT | -0.065% | 16.6% | 1929 |
| LL@2007-11-09 | LL | 0.060% | -15.5% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00882 | -54.9% | -0.4841% | 12.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00772 | 62.1% | 0.4795% | -12.3% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00758 | -62.3% | -0.4720% | 12.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00533 | 76.3% | 0.4066% | -10.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00583 | -64.0% | -0.3734% | 9.6% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00573 | -58.3% | -0.3340% | 8.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00470 | 70.5% | 0.3317% | -8.5% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00578 | 56.9% | 0.3290% | -8.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00538 | -59.5% | -0.3205% | 8.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00367 | -81.2% | -0.2982% | 7.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.37 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **31,418**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
