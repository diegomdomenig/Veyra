# dx_spec_weekday_tilt__w10_z

Speculative score (rank mean of idiosyncratic vol, MAX and unprofitability) long into Fridays, short into Mondays (Birru 2018) [W=10, z].

Family D, catalogue idea C5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.11 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-2.33** |
| Sharpe, net, traded one session later | -2.75 |
| Sharpe, net of the cost model ($100M) | -4.75 |
| annual return, net of 5 bps | -4.15% |
| daily turnover | 32.0% |
| cost-model cost a year | 9.27% |
| long leg / short leg excess return a year | -0.24% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 39% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.07 | 0.00 | -0.04 | 0.05 | 0.13 | 0.01 | 0.03 | 0.01 | -0.06 | 0.01 | -0.12 | 0.02 | 0.07 | 0.04 | -2.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.89 | 0.73 | -9.11% | 9.78% | 77.6% |
| 2 | -4.27 | 0.53 | -7.54% | 8.17% | 64.9% |
| 5 | -3.65 | 0.47 | -6.22% | 6.73% | 53.4% |
| 10 | -3.10 | 0.23 | -5.26% | 5.39% | 42.8% |
| 20 | -2.33 | 0.08 | -4.15% | 4.03% | 32.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.04 | -0.48 | 0.04 | 0.04 | 0.01 | 0.17 | -0.31 | 0.02 | 0.20 | -0.18 | 0.29 | -0.24 | 0.05 | 0.01 | 0.02 | -0.05 | 0.04 | 0.09 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 0.41 | -2.10 |
| 2013 | 0.84 | 0.85 | -2.35 |
| 2014 | 0.30 | -0.33 | -3.28 |
| 2015 | 1.59 | -1.90 | -4.30 |
| 2016 | 0.23 | -0.68 | -2.94 |
| 2017 | 0.21 | 1.74 | -0.33 |
| 2018 | -0.33 | 0.36 | -2.02 |
| 2019 | 0.35 | 0.41 | -1.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.26 | 0.43 |
