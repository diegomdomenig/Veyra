# r2_pa57_ll_big_small_ind__g1_plain_mkt

PA57 on bars to t-1 with gamma = 1: the leaders' residual of t-1 / the follower's sd, market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.48 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 16.5% |
| cost-model cost a year | 6.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.43% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 60% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.83.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.41 |
| residual Sharpe after momentum and reversal | 0.65 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.44 |
| rank IC x 100 | 0.21 | 0.24 |
| IC t-stat | 1.10 | 1.03 |
| P&L t-stat, gross, unsmoothed | 1.23 | 1.26 |
| Sharpe, gross, best-net half-life | 0.39 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.65** | -0.02 | -0.21 | 0.09 |
| unsmoothed (h0) | 0.41 | 0.65 | -0.02 | -0.21 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.25 | 0.10 | 0.06 | -0.04 | -0.00 | 0.50 | 0.18 | 0.27 | 0.17 | -0.33 | -0.35 | -0.27 | -0.25 | 0.26 | 0.41 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.48 | 0.41 | -15.33% | 16.48% | 130.8% |
| 2 | -2.95 | 0.01 | -10.50% | 10.29% | 81.6% |
| 5 | -1.95 | 0.04 | -7.11% | 7.01% | 55.6% |
| 10 | -1.31 | 0.12 | -4.89% | 5.08% | 40.3% |
| 20 | -0.75 | 0.29 | -2.80% | 3.62% | 28.7% |
| 40 | -0.35 | 0.39 | -1.33% | 2.54% | 20.2% |
| 60 | -0.22 | 0.39 | -0.83% | 2.07% | 16.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | -0.27 | -0.25 | 0.08 | -0.07 | -0.12 | 0.16 | 0.00 | 0.23 | 0.12 | -0.20 | 0.16 | -0.24 | -0.10 | 0.07 | -0.02 | 0.34 | -0.01 | -0.37 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 0.46 | -7.57 | 0.46 | -7.57 | 0.66 | -0.29 |
| 2013 | -0.59 | -1.30 | -11.02 | -1.30 | -11.02 | 1.26 | -0.04 |
| 2014 | -0.38 | 0.31 | -5.67 | 0.31 | -5.67 | -0.51 | -1.42 |
| 2015 | -0.68 | -0.77 | -6.08 | -0.77 | -6.08 | 0.74 | 0.11 |
| 2016 | -0.46 | -1.58 | -6.32 | -1.58 | -6.32 | -0.76 | -1.54 |
| 2017 | 1.56 | 1.89 | -3.67 | 1.89 | -3.67 | 0.39 | -0.19 |
| 2018 | 0.46 | 0.75 | -4.65 | 0.75 | -4.65 | 1.89 | 1.18 |
| 2019 | 0.29 | 0.59 | -4.73 | 0.59 | -4.73 | 0.17 | -0.57 |
| 2020 | 0.84 | 1.36 | -1.30 | 1.36 | -1.30 | 0.83 | 0.58 |
| 2021 | 0.52 | 1.16 | -3.85 | 1.16 | -3.85 | -0.60 | -1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: 79% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.44% against 1.40%).
- Against the market: long side 0.55% a year (Sharpe 0.26), short side 0.85% (Sharpe 0.39; positive = its names lagged the market); long share 39%. Raw: long 8.43%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 1.37% | 0.73 | 0.48 |
| mid | 8% | 0.12% | 0.07 | 0.43 |
| high | -6% | -0.08% | -0.11 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAWW@2006-05-31 | AAWW | -0.045% | -3.2% | 2517 |
| CBT@2004-01-02 | CBT | -0.042% | -3.0% | 2517 |
| PETS@2004-01-23 | PETS | -0.040% | -2.9% | 2517 |
| ERI@2014-09-22 | CZR | 0.039% | 2.8% | 809 |
| MTX@2004-01-02 | MTX | -0.037% | -2.7% | 2517 |
| BCO@2004-01-02 | BCO | 0.031% | 2.3% | 2517 |
| GES@2004-01-02 | GES | 0.031% | 2.2% | 2517 |
| SCL@2004-01-02 | SCL | -0.031% | -2.2% | 2517 |
| SMP@2004-01-02 | SMP | 0.031% | 2.2% | 2411 |
| KRA@2009-12-17 | KRA | -0.031% | -2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1836% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1477% | -1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00143 | 92.6% | 0.1321% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1306% | 0.9% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00187 | 69.6% | 0.1299% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1255% | 0.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00186 | 66.2% | 0.1228% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 130.4% | -0.1212% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00069 | 172.2% | -0.1196% | -0.9% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00133 | 86.9% | -0.1158% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.16 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **86,543**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
