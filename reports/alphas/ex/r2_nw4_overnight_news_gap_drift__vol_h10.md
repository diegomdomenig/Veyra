# r2_nw4_overnight_news_gap_drift__vol_h10

As __h10 with scale = vol.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.08** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.05 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.04 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -109% / 41% / 46% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.16 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | -0.20 | -0.13 |
| residual Sharpe after momentum and reversal | 0.05 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.10 |
| rank IC x 100 | -0.05 | -0.09 |
| IC t-stat | -1.15 | -1.94 |
| P&L t-stat, gross, unsmoothed | -0.64 | -0.40 |
| Sharpe, gross, best-net half-life | 0.00 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.08 | **0.05** | 0.05 | -0.00 | 0.01 |
| unsmoothed (h0) | -0.20 | -0.17 | 0.06 | -0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.06 | 0.01 | -0.00 | 0.10 | 0.19 | -0.07 | 0.06 | 0.03 | -0.07 | -0.05 | -0.07 | -0.03 | 0.09 | 0.07 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | -0.20 | -6.98% | 5.67% | 45.0% |
| 2 | -0.88 | 0.04 | -3.24% | 3.14% | 25.0% |
| 5 | -0.71 | 0.08 | -2.11% | 2.11% | 16.7% |
| 10 | -0.69 | -0.00 | -1.67% | 1.41% | 11.2% |
| 20 | -0.68 | -0.09 | -1.36% | 0.92% | 7.3% |
| 40 | -0.56 | -0.04 | -0.96% | 0.64% | 5.1% |
| 60 | -0.48 | 0.00 | -0.79% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.02 | -0.04 | -0.00 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.08 | 0.01 | 0.01 | 0.00 | 0.00 | 0.01 | 0.01 | 0.01 | -0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.16 | -1.15 | -0.61 | -2.01 | 0.24 | -0.32 |
| 2013 | -0.02 | 2.12 | 1.03 | 2.52 | 1.21 | 0.79 | 0.21 |
| 2014 | -0.40 | -2.91 | -3.99 | -2.37 | -3.90 | -1.76 | -2.29 |
| 2015 | 0.15 | 0.52 | -0.42 | -0.93 | -2.29 | 0.44 | -0.07 |
| 2016 | -0.26 | -0.64 | -1.39 | -0.89 | -1.85 | -0.88 | -1.35 |
| 2017 | -0.08 | 0.35 | -0.60 | 0.75 | -0.32 | 1.55 | 0.93 |
| 2018 | 0.09 | 0.09 | -0.67 | -0.18 | -1.36 | 0.68 | 0.15 |
| 2019 | -0.14 | -0.33 | -1.01 | -0.62 | -1.61 | -0.36 | -0.81 |
| 2020 | 0.06 | 1.05 | 0.54 | -0.40 | -1.27 | -0.77 | -1.13 |
| 2021 | 0.27 | 0.15 | -0.62 | 0.42 | -0.54 | 0.98 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.08

- Top 1% of name-days: -109% of the gross P&L (41% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.11% against 0.24%).
- Against the market: long side 0.18% a year (Sharpe 0.06), short side 0.05% (Sharpe 0.02; positive = its names lagged the market); long share 77%. Raw: long 8.07%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 326% | 0.80% | 0.45 | 0.24 |
| mid | -80% | -0.19% | -0.10 | 0.32 |
| high | -146% | -0.36% | -0.19 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.187% | -76.5% | 2517 |
| XENT@2014-07-24 | XENT | -0.146% | -59.6% | 1576 |
| PRTA@2012-12-21 | PRTA | 0.142% | 58.0% | 1895 |
| AAC@2014-10-02 | AAC | -0.107% | -43.9% | 236 |
| POL@2004-01-02 | AVNT | 0.105% | 42.9% | 2517 |
| ARIA@2004-01-02 |  | 0.105% | 42.8% | 1232 |
| AYR@2006-08-08 |  | 0.102% | 41.9% | 1979 |
| RETA@2016-05-26 | RETA | 0.101% | 41.5% | 823 |
| WPI@2004-01-02 |  | -0.101% | -41.3% | 2116 |
| ARVN@2018-09-27 | ARVN | 0.099% | 40.6% | 412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.01930 | -50.9% | -0.9828% | -40.3% |  |
| 2020-11-04 | PRTA@2012-12-21 | PRTA | 0.03907 | 22.7% | 0.8873% | 36.4% |  |
| 2020-05-29 | ARVN@2018-09-27 | ARVN | -0.03433 | -25.8% | 0.8864% | 36.3% |  |
| 2019-11-06 | AYR@2006-08-08 | AYR | 0.04637 | 17.0% | 0.7866% | 32.3% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01517 | 51.7% | -0.7846% | -32.2% |  |
| 2016-11-02 | XENT@2014-07-24 | XENT | 0.01810 | -43.2% | -0.7817% | -32.1% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.01430 | 45.5% | 0.6513% | 26.7% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.01415 | 43.1% | -0.6094% | -25.0% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | -0.01452 | -41.8% | 0.6071% | 24.9% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00835 | 69.6% | 0.5814% | 23.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.20

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -1.18% against -1.06%).
- Against the market: long side -1.12% a year (Sharpe -0.25), short side 0.04% (Sharpe 0.01; positive = its names lagged the market); long share 103%. Raw: long 6.85%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -100% | 1.06% | 0.31 | 0.24 |
| mid | 69% | -0.73% | -0.20 | 0.32 |
| high | 131% | -1.39% | -0.43 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.302% | 28.5% | 313 |
| AAC@2014-10-02 | AAC | -0.275% | 25.9% | 15 |
| PRTA@2012-12-21 | PRTA | 0.260% | -24.5% | 151 |
| ARIA@2004-01-02 | ARIA | 0.247% | -23.3% | 307 |
| RETA@2016-05-26 | RETA | 0.224% | -21.1% | 83 |
| AVII@2004-01-02 | SRPT | -0.220% | 20.7% | 414 |
| ENDP@2004-01-02 | ENDP | -0.209% | 19.7% | 230 |
| AYR@2006-08-08 |  | 0.208% | -19.6% | 74 |
| CUB@2004-01-02 | CUB | 0.193% | -18.2% | 184 |
| ALLK@2018-07-19 | ALLK | -0.181% | 17.1% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.04521 | -50.9% | -2.3020% | 21.7% |  |
| 2019-11-06 | AYR@2006-08-08 | AYR | 0.09455 | 17.0% | 1.6038% | -15.1% |  |
| 2020-11-04 | PRTA@2012-12-21 | PRTA | 0.06437 | 22.7% | 1.4620% | -13.8% |  |
| 2017-08-25 | ADMS@2014-04-10 | ADMS | 0.03599 | 40.1% | 1.4417% | -13.6% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.02276 | 57.0% | 1.2973% | -12.2% |  |
| 2016-11-03 | DPLO@2014-10-10 | DPLO | -0.02984 | -42.1% | 1.2575% | -11.9% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.03015 | -39.4% | 1.1874% | -11.2% |  |
| 2020-10-30 | TCDA@2018-06-28 | TCDA | -0.03887 | 28.8% | -1.1207% | 10.6% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.01586 | 68.1% | 1.0797% | -10.2% |  |
| 2019-11-05 | EPZM@2013-05-31 | EPZM | 0.05770 | 18.5% | 1.0650% | -10.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.14 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **43,038**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
