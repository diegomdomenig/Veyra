# r2_pa57_ll_big_small_ind__plain_mkt

PA57 on bars to t-1 (matched-lag gamma), market + style.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 11% / 28% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.72 |
| Sharpe, net, traded one session later | -1.76 |
| Sharpe, net of the cost model ($100M) | -4.43 |
| annual return, net of 5 bps | -3.77% |
| daily turnover | 16.6% |
| cost-model cost a year | 8.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / -1.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.32 |
| residual Sharpe after momentum and reversal | 0.34 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.38 |
| rank IC x 100 | 0.11 | 0.15 |
| IC t-stat | 1.04 | 1.22 |
| P&L t-stat, gross, unsmoothed | 0.90 | 1.15 |
| Sharpe, gross, best-net half-life | -0.67 | -0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.75 | -1.42 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.34** | -0.02 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.25 | 0.34 | -0.02 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.04 | 0.08 | -0.03 | 0.02 | 0.18 | 0.09 | 0.09 | 0.08 | -0.12 | -0.11 | -0.06 | -0.02 | 0.11 | 0.07 | -1.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.72 | 0.25 | -15.33% | 15.65% | 124.2% |
| 2 | -4.82 | -0.30 | -11.34% | 10.39% | 82.5% |
| 5 | -3.48 | -0.37 | -8.14% | 7.03% | 55.8% |
| 10 | -2.72 | -0.45 | -6.35% | 5.04% | 40.0% |
| 20 | -2.22 | -0.54 | -5.03% | 3.56% | 28.3% |
| 40 | -1.82 | -0.57 | -4.03% | 2.52% | 20.0% |
| 60 | -1.75 | -0.67 | -3.77% | 2.09% | 16.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.16 | -0.15 | -0.04 | -0.06 | -0.05 | 0.00 | -0.04 | 0.03 | -0.13 | 0.06 | -0.03 | 0.00 | 0.05 | 0.06 | -0.08 | 0.18 | 0.04 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.21 | -10.79 | 0.21 | -10.79 | -0.11 | -1.58 |
| 2013 | 0.23 | 0.11 | -12.52 | 0.11 | -12.52 | -0.62 | -2.18 |
| 2014 | -0.22 | 0.32 | -8.64 | 0.32 | -8.64 | -2.20 | -3.28 |
| 2015 | -0.31 | -0.24 | -7.50 | -0.24 | -7.50 | -0.35 | -1.61 |
| 2016 | 0.07 | -0.35 | -8.67 | -0.35 | -8.67 | -0.80 | -2.16 |
| 2017 | 0.36 | 0.60 | -7.79 | 0.60 | -7.79 | -0.64 | -1.85 |
| 2018 | -0.13 | -0.92 | -9.31 | -0.92 | -9.31 | -0.14 | -1.25 |
| 2019 | -0.10 | -0.73 | -9.73 | -0.73 | -9.73 | -0.34 | -1.44 |
| 2020 | 0.64 | 1.14 | -2.25 | 1.14 | -2.25 | -0.76 | -1.37 |
| 2021 | 0.34 | 1.13 | -6.56 | 1.13 | -6.56 | -0.70 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: 29% of the gross P&L (11% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.65% against 0.57%).
- Against the market: long side 0.45% a year (Sharpe 0.26), short side 0.12% (Sharpe 0.07; positive = its names lagged the market); long share 79%. Raw: long 8.33%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 0.91% | 0.60 | 0.49 |
| mid | -39% | -0.22% | -0.18 | 0.43 |
| high | -22% | -0.12% | -0.22 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.055% | 9.7% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.050% | -8.8% | 1386 |
| PLCE@2004-01-02 | PLCE | -0.045% | -7.9% | 2511 |
| TGI@2004-01-02 | TGI | 0.043% | 7.7% | 2517 |
| GIII@2004-01-02 | GIII | 0.043% | 7.7% | 2517 |
| PBF@2012-12-13 | PBF | 0.040% | 7.0% | 1845 |
| ONCE@2015-01-30 | ONCE | 0.035% | 6.2% | 648 |
| BECN@2004-09-23 | BECN | 0.035% | 6.2% | 2298 |
| PLAY@2014-10-10 | PLAY | 0.035% | 6.1% | 1223 |
| SEM@2009-09-25 | SEM | -0.035% | -6.1% | 2284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00129 | 172.2% | -0.2220% | -3.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00171 | 112.4% | 0.1923% | 3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1880% | -3.3% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00171 | 103.9% | -0.1774% | -3.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00088 | 193.5% | 0.1700% | 3.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00139 | 119.6% | 0.1666% | 2.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00117 | 130.0% | 0.1522% | 2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00126 | 120.1% | 0.1513% | 2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 130.4% | -0.1472% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1425% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | -0.01 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **85,493**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
