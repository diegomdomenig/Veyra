# dx_spec_weekday_tilt

Speculative score (rank mean of idiosyncratic vol, MAX and unprofitability) long into Fridays, short into Mondays (Birru 2018) [W=21, rank].

Family D, catalogue idea C5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 2.20 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.04 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **-3.04** |
| Sharpe, net, traded one session later | -3.47 |
| Sharpe, net of the cost model ($100M) | -5.82 |
| annual return, net of 5 bps | -4.88% |
| daily turnover | 42.7% |
| cost-model cost a year | 11.14% |
| long leg / short leg excess return a year | 0.54% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.03 | 0.04 | -0.01 | -0.04 | 0.02 | 0.13 | 0.00 | 0.04 | 0.02 | -0.06 | -0.06 | -0.08 | 0.00 | 0.05 | 0.03 | -3.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.81 | 0.70 | -9.25% | 9.78% | 77.7% |
| 2 | -5.10 | 0.58 | -8.33% | 8.94% | 71.0% |
| 5 | -4.29 | 0.75 | -6.99% | 7.88% | 62.6% |
| 10 | -3.72 | 0.64 | -5.96% | 6.69% | 53.1% |
| 20 | -3.04 | 0.48 | -4.88% | 5.38% | 42.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.11 | -0.52 | 0.15 | 0.02 | -0.01 | 0.20 | -0.31 | 0.10 | 0.14 | -0.19 | 0.28 | -0.24 | 0.05 | -0.04 | 0.04 | -0.10 | -0.04 | 0.08 | -0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | -0.37 | -3.86 |
| 2013 | 0.97 | 1.12 | -3.49 |
| 2014 | 0.39 | -0.73 | -5.28 |
| 2015 | 1.66 | -0.60 | -4.29 |
| 2016 | 0.36 | 0.13 | -3.05 |
| 2017 | -0.01 | 1.89 | -1.02 |
| 2018 | -1.04 | 1.09 | -2.64 |
| 2019 | 0.14 | 0.88 | -2.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.09 | 0.50 |
