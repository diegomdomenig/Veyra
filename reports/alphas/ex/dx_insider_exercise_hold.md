# dx_insider_exercise_hold

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=126, rank].

Family D, catalogue idea IN8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 206% / 16% / 79% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -0.68 |
| IC t-stat (Newey-West, 10 lags) | -2.24 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / -0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.40 | **0.20** | 0.20 | 0.02 | 0.29 |
| unsmoothed (h0) | 0.40 | 0.20 | 0.20 | 0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.25 | -0.04 | -0.02 | 0.04 | 0.49 | -0.05 | 0.46 | -0.02 | -0.33 | -0.38 | -0.32 | -0.39 | 0.37 | 0.47 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.40 | 0.02% | 0.40% | 3.1% |
| 2 | 0.03 | 0.38 | 0.04% | 0.33% | 2.6% |
| 5 | 0.03 | 0.36 | 0.04% | 0.31% | 2.5% |
| 10 | 0.02 | 0.35 | 0.04% | 0.30% | 2.3% |
| 20 | 0.05 | 0.37 | 0.08% | 0.28% | 2.2% |
| 40 | 0.08 | 0.39 | 0.13% | 0.26% | 2.1% |
| 60 | 0.09 | 0.40 | 0.16% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.23 | -0.23 | -0.23 | -0.24 | -0.24 | -0.24 | -0.23 | -0.23 | -0.23 | -0.22 | -0.23 | -0.24 | -0.25 | -0.25 | -0.24 | -0.24 | -0.25 | -0.24 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 0.95 | 0.37 | 0.95 | 0.37 | 0.81 | 0.37 |
| 2013 | -0.64 | 0.16 | -0.45 | 0.16 | -0.45 | 0.58 | 0.09 |
| 2014 | -0.36 | -0.07 | -0.67 | -0.07 | -0.67 | -0.32 | -0.76 |
| 2015 | -0.41 | 1.66 | 1.22 | 1.66 | 1.22 | 1.85 | 1.50 |
| 2016 | -0.29 | -1.19 | -1.54 | -1.19 | -1.54 | -1.20 | -1.48 |
| 2017 | -0.33 | 0.45 | -0.03 | 0.45 | -0.03 | 0.86 | 0.47 |
| 2018 | -0.02 | 1.11 | 0.66 | 1.11 | 0.66 | 0.58 | 0.22 |
| 2019 | -0.29 | 0.37 | -0.03 | 0.37 | -0.03 | 0.95 | 0.63 |
| 2020 | -0.25 | 2.16 | 1.89 | 2.16 | 1.89 | 1.96 | 1.72 |
| 2021 | 0.48 | -1.74 | -2.07 | -1.74 | -2.07 | -1.46 | -1.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.40

- Top 1% of name-days: 206% of the gross P&L (16% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.60% against 0.67%).
- Against the market: long side 0.80% a year (Sharpe 0.37), short side -0.14% (Sharpe -0.14; positive = its names lagged the market); long share 121%. Raw: long 8.69%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.04% | -0.05 | 0.30 |
| mid | 123% | 0.82% | 0.79 | 0.33 |
| high | -16% | -0.11% | -0.15 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWP@2004-01-02 | TREX | 0.068% | 10.3% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.067% | 10.0% | 1595 |
| MGNX@2013-10-10 | MGNX | 0.059% | 8.9% | 1742 |
| ICPT@2012-10-11 | ICPT | 0.054% | 8.0% | 2013 |
| EXAS@2004-01-02 | EXAS | 0.049% | 7.4% | 2516 |
| HUBS@2014-10-09 | HUBS | 0.049% | 7.3% | 1574 |
| NVRO@2014-11-06 | NVRO | 0.045% | 6.8% | 1552 |
| REGI@2012-01-19 | REGI | 0.044% | 6.6% | 2098 |
| NVR@2004-01-02 | NVR | 0.044% | 6.6% | 2517 |
| IT@2004-01-02 | IT | 0.043% | 6.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00196 | 230.9% | 0.4521% | 6.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00264 | 168.1% | 0.4443% | 6.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00219 | 193.5% | 0.4229% | 6.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00125 | 281.1% | 0.3516% | 5.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00178 | 140.1% | 0.2495% | 3.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00187 | 119.6% | 0.2241% | 3.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00218 | 95.1% | 0.2074% | 3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00170 | 120.1% | 0.2042% | 3.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00196 | 103.9% | 0.2040% | 3.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00225 | 88.3% | 0.1985% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.03 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **83,253**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
