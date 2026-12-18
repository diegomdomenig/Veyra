# r2_fs88_line_item_withdrawal__ctrl_ag

Control: minus asset growth (log total assets against 252 sessions earlier, first-reported), whole universe.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.20 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.26 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -323% / 13% / -34% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -1.03 |
| IC t-stat (Newey-West, 10 lags) | -3.06 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0037 / -3.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / -0.57% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | -0.00 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.01 |
| residual Sharpe after momentum and reversal | 0.20 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.03 |
| rank IC x 100 | -0.37 | -0.28 |
| IC t-stat | -3.06 | -2.00 |
| P&L t-stat, gross, unsmoothed | -0.64 | -0.02 |
| Sharpe, gross, best-net half-life | -0.16 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.16 | **0.20** | -0.32 | -0.08 | 0.36 |
| unsmoothed (h0) | -0.22 | 0.16 | -0.34 | -0.08 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.30 | -0.01 | 0.00 | -0.17 | -0.57 | 0.13 | -0.65 | 0.08 | 0.42 | 0.42 | 0.31 | 0.44 | -0.50 | 0.74 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.22 | -1.23% | 0.46% | 3.6% |
| 2 | -0.49 | -0.24 | -1.19% | 0.36% | 2.9% |
| 5 | -0.48 | -0.24 | -1.17% | 0.33% | 2.6% |
| 10 | -0.47 | -0.24 | -1.14% | 0.31% | 2.5% |
| 20 | -0.45 | -0.22 | -1.09% | 0.30% | 2.4% |
| 40 | -0.41 | -0.19 | -1.00% | 0.29% | 2.3% |
| 60 | -0.37 | -0.16 | -0.93% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.39 | -0.39 | -0.40 | -0.39 | -0.39 | -0.39 | -0.39 | -0.38 | -0.38 | -0.37 | -0.37 | -0.39 | -0.39 | -0.38 | -0.39 | -0.39 | -0.39 | -0.39 | -0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 1.86 | 1.48 | 1.53 | 0.99 | 1.86 | 1.48 |
| 2013 | -0.13 | 0.67 | 0.27 | 0.36 | -0.19 | 0.67 | 0.27 |
| 2014 | -0.08 | 0.11 | -0.23 | -0.41 | -0.87 | 0.11 | -0.23 |
| 2015 | -1.00 | -1.45 | -1.66 | -1.30 | -1.57 | -1.45 | -1.66 |
| 2016 | 0.57 | 2.28 | 2.07 | 2.59 | 2.30 | 2.28 | 2.07 |
| 2017 | -0.90 | -1.38 | -1.65 | -1.09 | -1.46 | -1.38 | -1.65 |
| 2018 | -0.45 | -0.51 | -0.78 | -0.77 | -1.14 | -0.51 | -0.78 |
| 2019 | -0.79 | -0.84 | -1.09 | -0.95 | -1.28 | -0.84 | -1.09 |
| 2020 | -1.31 | -2.19 | -2.36 | -2.02 | -2.23 | -2.19 | -2.36 |
| 2021 | 0.03 | 1.03 | 0.88 | 0.82 | 0.62 | 1.03 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.16

- Top 1% of name-days: -323% of the gross P&L (13% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.62% against -0.39%).
- Against the market: long side 0.19% a year (Sharpe 0.15), short side -0.57% (Sharpe -0.34; positive = its names lagged the market); long share -49%. Raw: long 8.05%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -55% | 0.22% | 0.22 | 0.33 |
| mid | 158% | -0.62% | -0.50 | 0.34 |
| high | -3% | 0.01% | 0.01 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.072% | -18.3% | 2285 |
| STRP@2013-08-01 |  | 0.062% | -15.9% | 565 |
| AMC@2013-12-18 | AMC | 0.046% | -11.8% | 1465 |
| ENPH@2012-03-30 | ENPH | -0.044% | 11.3% | 989 |
| AVII@2004-01-02 | SRPT | 0.044% | -11.2% | 2328 |
| SEDG@2015-03-26 | SEDG | -0.041% | 10.4% | 1407 |
| NFLX@2004-01-02 | NFLX | -0.040% | 10.2% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.037% | 9.5% | 2361 |
| ESPR@2013-06-26 | ESPR | 0.036% | -9.1% | 1762 |
| SGMS@2004-01-02 | SGMS | 0.035% | -9.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00179 | 199.7% | 0.3571% | -9.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00135 | 193.5% | 0.2619% | -6.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2524% | 6.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2093% | -5.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00134 | 151.2% | 0.2024% | -5.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00207 | 95.2% | 0.1970% | -5.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00112 | 172.2% | 0.1932% | -4.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00107 | 168.1% | 0.1804% | -4.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00280 | 61.9% | 0.1733% | -4.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00167 | 95.9% | 0.1607% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: -146% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -0.69% against -0.52%).
- Against the market: long side -0.02% a year (Sharpe -0.01), short side -0.50% (Sharpe -0.29; positive = its names lagged the market); long share 3%. Raw: long 7.84%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | 0.19% | 0.19 | 0.33 |
| mid | 91% | -0.48% | -0.36 | 0.34 |
| high | 46% | -0.24% | -0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.076% | -14.5% | 2285 |
| STRP@2013-08-01 |  | 0.050% | -9.5% | 565 |
| AMC@2013-12-18 | AMC | 0.048% | -9.1% | 1465 |
| CLF@2004-01-02 | CLF | -0.043% | 8.1% | 2223 |
| TSLA@2010-06-29 | TSLA | -0.042% | 8.0% | 2361 |
| MNK@2013-07-01 | MNK | -0.036% | 6.9% | 1272 |
| NFLX@2004-01-02 | NFLX | -0.036% | 6.9% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.035% | 6.8% | 989 |
| AVII@2004-01-02 | SRPT | 0.035% | -6.7% | 2328 |
| SEDG@2015-03-26 | SEDG | -0.034% | 6.5% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00150 | 199.7% | 0.2988% | -5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00121 | 230.9% | 0.2802% | -5.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00085 | 281.1% | -0.2393% | 4.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00111 | 193.5% | 0.2147% | -4.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00119 | 168.1% | 0.1999% | -3.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00105 | 172.2% | 0.1806% | -3.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00189 | 95.2% | 0.1798% | -3.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00160 | 103.9% | 0.1658% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00108 | 151.2% | 0.1632% | -3.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00116 | 134.8% | 0.1562% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.43 | -0.28 | -0.49 |

## Trials

Trials in this window, every evaluation counted: **51,130**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
