# r2_ma63_subindustry_etf_momentum__oos_ind1_w126s21

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos_ind1, spread sums over rows t-126 .. t-22 (6-1).

Family MA, catalogue idea MA63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.02 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.14 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 12% / -33% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.18 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.45 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.06 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.08 | 0.05 |
| residual Sharpe after momentum and reversal | 0.02 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.07 |
| rank IC x 100 | 0.10 | 0.21 |
| IC t-stat | 1.18 | 1.55 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.16 |
| Sharpe, gross, best-net half-life | 0.13 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.14 | **0.02** | 0.12 | -0.00 | 0.12 |
| unsmoothed (h0) | 0.08 | -0.05 | 0.11 | 0.00 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.01 | -0.01 | 0.00 | -0.09 | 0.41 | 0.12 | 0.06 | 0.08 | -0.14 | -0.17 | -0.11 | -0.09 | 0.08 | 0.22 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.08 | -2.20% | 2.07% | 16.4% |
| 2 | -0.64 | 0.14 | -0.96% | 0.92% | 7.3% |
| 5 | -0.45 | 0.14 | -0.67% | 0.63% | 5.0% |
| 10 | -0.39 | 0.11 | -0.57% | 0.49% | 3.9% |
| 20 | -0.36 | 0.08 | -0.54% | 0.40% | 3.2% |
| 40 | -0.31 | 0.08 | -0.46% | 0.34% | 2.7% |
| 60 | -0.24 | 0.13 | -0.36% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.11 | 0.12 | 0.11 | 0.10 | 0.11 | 0.15 | 0.14 | 0.12 | 0.12 | 0.11 | 0.10 | 0.08 | 0.06 | 0.09 | 0.05 | 0.06 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.91 | -1.59 | -1.29 | -3.10 | 0.09 | -0.33 |
| 2013 | -0.22 | 0.03 | -0.69 | -0.21 | -1.96 | -0.21 | -0.72 |
| 2014 | -0.23 | -1.07 | -1.92 | -0.84 | -3.36 | -0.68 | -1.19 |
| 2015 | 0.89 | 2.81 | 2.29 | 2.80 | 1.39 | 2.20 | 1.88 |
| 2016 | 0.08 | -0.50 | -1.14 | -0.50 | -2.28 | -1.28 | -1.64 |
| 2017 | 0.11 | 0.47 | -0.24 | 0.49 | -1.24 | 0.71 | 0.21 |
| 2018 | 0.02 | 0.50 | -0.21 | 0.28 | -1.56 | 0.22 | -0.19 |
| 2019 | 0.07 | -0.55 | -1.25 | -0.88 | -2.67 | -0.44 | -0.89 |
| 2020 | 0.22 | 0.13 | -0.28 | -0.04 | -1.00 | 0.56 | 0.26 |
| 2021 | 0.04 | -0.07 | -0.54 | 0.24 | -0.97 | -0.41 | -0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.14

- Top 1% of name-days: -91% of the gross P&L (12% of the absolute contributions); top 10 names: -33%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.21% against 0.21%).
- Against the market: long side 0.51% a year (Sharpe 0.38), short side -0.31% (Sharpe -0.23; positive = its names lagged the market); long share 259%. Raw: long 8.38%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.18% | 0.21 | 0.29 |
| mid | 21% | 0.04% | 0.06 | 0.32 |
| high | -5% | -0.01% | -0.01 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JAZZ@2007-06-01 | JAZZ | -0.035% | -16.1% | 2412 |
| HAL@2004-01-02 | HAL | -0.032% | -14.9% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.031% | -14.2% | 2096 |
| JOYG@2004-01-02 |  | 0.029% | 13.5% | 1340 |
| ALLY@2014-04-10 | ALLY | -0.028% | -13.0% | 1257 |
| NKTR@2004-01-02 | NKTR | 0.026% | 12.1% | 2517 |
| BYD@2004-01-02 | BYD | 0.025% | 11.8% | 2517 |
| BPFH@2004-01-02 |  | -0.025% | -11.8% | 2411 |
| EXXI@2007-08-01 | EXXI | 0.025% | 11.8% | 733 |
| HBHC@2004-01-02 | HWC | -0.025% | -11.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00142 | 97.6% | -0.1386% | -6.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00279 | -44.4% | 0.1240% | 5.8% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.00280 | -37.6% | -0.1053% | -4.9% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00205 | 47.9% | 0.0981% | 4.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00074 | 124.5% | 0.0921% | 4.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00097 | 95.2% | 0.0920% | 4.3% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00157 | 56.9% | -0.0896% | -4.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00102 | 87.0% | 0.0889% | 4.1% |  |
| 2020-03-09 | PTEN@2004-01-02 | PTEN | 0.00199 | -44.7% | -0.0889% | -4.1% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00188 | 46.6% | -0.0879% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -91% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.11% against 0.12%).
- Against the market: long side 0.44% a year (Sharpe 0.33), short side -0.34% (Sharpe -0.25; positive = its names lagged the market); long share 447%. Raw: long 8.32%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.10% | 0.11 | 0.29 |
| mid | 17% | 0.02% | 0.03 | 0.32 |
| high | 3% | 0.00% | 0.00 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JAZZ@2007-06-01 | JAZZ | -0.036% | -30.0% | 2412 |
| HAL@2004-01-02 | HAL | -0.035% | -29.5% | 2517 |
| X@2004-01-02 | X | 0.031% | 26.0% | 2517 |
| PTEN@2004-01-02 | PTEN | -0.029% | -24.0% | 2096 |
| EXXI@2007-08-01 | EXXI | 0.027% | 22.9% | 733 |
| JOYG@2004-01-02 |  | 0.027% | 22.3% | 1340 |
| ALLY@2014-04-10 | ALLY | -0.027% | -22.3% | 1257 |
| ORA@2004-11-11 | ORA | 0.027% | 22.2% | 2517 |
| NAV@2004-01-02 |  | 0.026% | 21.9% | 2411 |
| BPFH@2004-01-02 |  | -0.026% | -21.7% | 2411 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00141 | 97.6% | -0.1374% | -11.5% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.00330 | -37.6% | -0.1243% | -10.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00269 | -44.4% | 0.1194% | 10.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00063 | 172.2% | 0.1081% | 9.0% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.00200 | 47.9% | 0.0958% | 8.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00073 | 124.5% | 0.0905% | 7.6% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | -0.00156 | 56.9% | -0.0889% | -7.4% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.00190 | 46.6% | -0.0884% | -7.4% |  |
| 2020-03-09 | SLB@2004-01-02 | SLB | 0.00321 | -27.4% | -0.0880% | -7.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00092 | 95.9% | 0.0878% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.14 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **86,221**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
