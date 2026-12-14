# dx_spec_weekday_tilt__w21_z

Speculative score (rank mean of idiosyncratic vol, MAX and unprofitability) long into Fridays, short into Mondays (Birru 2018) [W=21, z].

Family D, catalogue idea C5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.92 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-2.06** |
| Sharpe, net, traded one session later | -2.37 |
| Sharpe, net of the cost model ($100M) | -4.57 |
| annual return, net of 5 bps | -3.60% |
| daily turnover | 31.7% |
| cost-model cost a year | 9.23% |
| long leg / short leg excess return a year | 0.24% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.08 | -0.00 | -0.07 | 0.03 | 0.14 | -0.01 | 0.03 | 0.03 | -0.06 | -0.00 | -0.12 | 0.03 | 0.07 | 0.05 | -2.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.97 | 0.65 | -9.21% | 9.79% | 77.7% |
| 2 | -4.23 | 0.58 | -7.60% | 8.32% | 66.0% |
| 5 | -3.56 | 0.58 | -6.10% | 6.80% | 54.0% |
| 10 | -2.89 | 0.44 | -4.91% | 5.39% | 42.7% |
| 20 | -2.06 | 0.38 | -3.60% | 3.99% | 31.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.16 | -0.56 | 0.09 | 0.08 | -0.05 | 0.24 | -0.34 | 0.05 | 0.18 | -0.20 | 0.30 | -0.25 | 0.02 | 0.03 | 0.01 | -0.07 | -0.05 | 0.06 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | 0.66 | -1.67 |
| 2013 | 0.90 | 1.05 | -2.17 |
| 2014 | 0.28 | -0.85 | -3.82 |
| 2015 | 1.64 | -1.39 | -3.85 |
| 2016 | 0.41 | -0.19 | -2.50 |
| 2017 | -0.04 | 2.06 | -0.03 |
| 2018 | -0.71 | 1.12 | -1.50 |
| 2019 | 0.21 | 0.65 | -1.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.09 | 0.45 |
