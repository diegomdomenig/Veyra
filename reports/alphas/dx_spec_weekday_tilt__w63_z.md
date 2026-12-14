# dx_spec_weekday_tilt__w63_z

Speculative score (rank mean of idiosyncratic vol, MAX and unprofitability) long into Fridays, short into Mondays (Birru 2018) [W=63, z].

Family D, catalogue idea C5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0016 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-1.42** |
| Sharpe, net, traded one session later | -1.44 |
| Sharpe, net of the cost model ($100M) | -3.69 |
| annual return, net of 5 bps | -3.81% |
| daily turnover | 34.0% |
| cost-model cost a year | 11.14% |
| long leg / short leg excess return a year | 0.56% / 0.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 39% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | 0.11 | -0.06 | 0.01 | 0.01 | 0.15 | -0.03 | 0.05 | 0.06 | -0.08 | -0.02 | -0.15 | -0.01 | 0.05 | 0.06 | -1.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.46 | 0.18 | -9.71% | 9.82% | 77.9% |
| 2 | -3.78 | 0.49 | -8.02% | 8.76% | 69.5% |
| 5 | -2.97 | 0.57 | -6.44% | 7.38% | 58.6% |
| 10 | -2.32 | 0.30 | -5.57% | 6.04% | 47.9% |
| 20 | -1.42 | 0.27 | -3.81% | 4.28% | 34.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.07 | -0.43 | 0.20 | 0.16 | -0.11 | 0.04 | -0.19 | 0.09 | 0.23 | -0.24 | 0.23 | -0.24 | 0.13 | 0.06 | -0.16 | 0.04 | -0.02 | 0.21 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 1.60 | -0.24 |
| 2013 | 0.60 | 1.54 | -1.28 |
| 2014 | -0.08 | -1.23 | -3.90 |
| 2015 | 1.62 | -0.17 | -2.18 |
| 2016 | 0.43 | -1.67 | -3.65 |
| 2017 | -0.21 | 0.78 | 0.05 |
| 2018 | -0.97 | 1.26 | -0.80 |
| 2019 | -0.39 | 0.38 | -1.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | -0.10 | 0.20 |
