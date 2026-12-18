# r2_ps62_weekly_lag_cont__net4_bot

__net4 within the less liquid half.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.52 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.55 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 14% / 36% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.71 |
| Sharpe, net, traded one session later | -2.53 |
| Sharpe, net of the cost model ($100M) | -11.26 |
| annual return, net of 5 bps | -4.56% |
| daily turnover | 38.0% |
| cost-model cost a year | 24.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.07% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.64 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.17 | 0.19 |
| residual Sharpe after momentum and reversal | 0.52 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.59 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.67 | 0.66 |
| P&L t-stat, gross, unsmoothed | 0.51 | 0.62 |
| Sharpe, gross, best-net half-life | 0.23 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -2.26 | -1.96 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.53 | **0.52** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.17 | 0.20 | 0.03 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.08 | -0.04 | -0.05 | 0.02 | -0.02 | -0.22 | -0.02 | -0.06 | -0.11 | 0.09 | 0.08 | 0.06 | 0.05 | -0.05 | 0.08 | -2.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.53 | 0.17 | -18.99% | 19.08% | 151.4% |
| 2 | -7.71 | 0.53 | -15.99% | 16.85% | 133.7% |
| 5 | -6.61 | 0.51 | -13.19% | 13.97% | 110.8% |
| 10 | -5.36 | 0.47 | -10.13% | 10.76% | 85.4% |
| 20 | -4.04 | 0.35 | -7.41% | 7.80% | 61.9% |
| 40 | -2.84 | 0.25 | -5.43% | 5.66% | 44.9% |
| 60 | -2.26 | 0.23 | -4.56% | 4.78% | 38.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.13 | 0.04 | -0.04 | -0.15 | 0.01 | 0.04 | 0.11 | -0.01 | -0.15 | -0.02 | 0.00 | 0.11 | 0.05 | -0.10 | -0.04 | -0.07 | 0.16 | 0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.07 | -9.64 | 1.93 | -11.33 | -0.85 | -3.61 |
| 2013 | 0.10 | -0.24 | -12.87 | -0.26 | -15.58 | -0.53 | -4.03 |
| 2014 | -0.07 | 0.62 | -10.12 | -0.72 | -12.80 | 0.57 | -1.90 |
| 2015 | 0.09 | 1.06 | -6.87 | 0.61 | -8.73 | 1.16 | -1.49 |
| 2016 | 0.07 | 0.75 | -6.80 | 0.54 | -8.21 | 0.83 | -1.81 |
| 2017 | -0.08 | 0.01 | -10.04 | 1.15 | -9.92 | -1.00 | -3.67 |
| 2018 | -0.18 | 0.03 | -9.61 | -0.85 | -11.89 | 0.80 | -1.80 |
| 2019 | -0.10 | 0.50 | -8.52 | 0.11 | -10.63 | 0.94 | -1.04 |
| 2020 | 0.07 | 0.94 | -3.88 | -0.69 | -6.80 | 1.58 | -0.38 |
| 2021 | 0.15 | -0.43 | -8.52 | 0.49 | -8.27 | -2.17 | -4.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.53

- Top 1% of name-days: 50% of the gross P&L (14% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.09% against 1.11%).
- Against the market: long side 0.79% a year (Sharpe 0.39), short side 0.32% (Sharpe 0.16; positive = its names lagged the market); long share 71%. Raw: long 8.66%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.86% | 0.52 | 0.66 |
| mid | 22% | 0.24% | 0.20 | 0.34 |
| high | 0% | 0.00% | 0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.062% | 5.6% | 1910 |
| ITCI@2014-01-31 | ITCI | 0.061% | 5.5% | 1594 |
| CVI@2007-10-23 | CVI | 0.053% | 4.8% | 2417 |
| OMER@2009-10-08 | OMER | -0.051% | -4.6% | 1741 |
| AERI@2013-10-25 | AERI | 0.048% | 4.3% | 1722 |
| SNCR@2006-06-15 | SNCR | 0.046% | 4.2% | 1614 |
| EROS@2013-11-13 | EROS | 0.045% | 4.1% | 962 |
| LJPC@2004-01-02 | LJPC | 0.044% | 4.0% | 651 |
| INSM@2004-01-02 | INSM | 0.043% | 3.9% | 2054 |
| QURE@2014-02-05 | QURE | 0.043% | 3.9% | 1301 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00241 | 230.9% | -0.5555% | -5.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00276 | 193.5% | 0.5345% | 4.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00332 | 110.5% | 0.3671% | 3.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00260 | 103.9% | -0.2704% | -2.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00246 | 109.7% | -0.2702% | -2.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00302 | 74.3% | -0.2246% | -2.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00247 | -89.9% | -0.2219% | -2.0% | yes |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00271 | -81.4% | -0.2206% | -2.0% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00124 | 170.8% | 0.2121% | 1.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00239 | 88.3% | 0.2108% | 1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -36% of the gross P&L (11% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.26% against 0.34%).
- Against the market: long side 0.44% a year (Sharpe 0.23), short side -0.11% (Sharpe -0.05; positive = its names lagged the market); long share 131%. Raw: long 8.32%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 132% | 0.45% | 0.28 | 0.67 |
| mid | -32% | -0.11% | -0.10 | 0.33 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMO@2004-01-02 | SGMO | -0.051% | -15.1% | 1674 |
| ADTN@2004-01-02 | ADTN | 0.050% | 14.8% | 2176 |
| DPII@2004-01-02 | INFI | 0.047% | 13.9% | 784 |
| SNCR@2006-06-15 | SNCR | 0.045% | 13.2% | 1493 |
| HIBB@2004-01-02 | HIBB | -0.044% | -13.1% | 2425 |
| ICHR@2016-12-09 | ICHR | 0.043% | 12.8% | 924 |
| ITCI@2014-01-31 | ITCI | 0.042% | 12.5% | 1395 |
| CWH@2016-10-07 | CWH | 0.042% | 12.4% | 621 |
| PETS@2004-01-23 | PETS | 0.041% | 12.1% | 2446 |
| GES@2004-01-02 | GES | -0.041% | -12.0% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00205 | 230.9% | -0.4730% | -14.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00197 | 193.5% | 0.3813% | 11.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00220 | 172.2% | 0.3786% | 11.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00183 | 170.8% | 0.3124% | 9.2% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00206 | 106.0% | -0.2182% | -6.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00166 | 119.6% | 0.1989% | 5.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00261 | 74.3% | -0.1939% | -5.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00193 | 92.6% | 0.1791% | 5.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00214 | 83.4% | 0.1788% | 5.3% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00306 | -58.1% | 0.1775% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.02 | 3.02 |

## Trials

Trials in this window, every evaluation counted: **72,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
