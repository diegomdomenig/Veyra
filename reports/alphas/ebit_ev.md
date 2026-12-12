# ebit_ev

TTM operating income over enterprise value (market cap + long-term debt - cash).

Family D, catalogue idea D1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year | -0.35% / -0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 74% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.28 | 0.09 | -0.05 | -0.17 | -0.54 | -0.02 | -0.33 | 0.10 | 0.29 | 0.24 | 0.66 | 0.29 | -0.20 | 0.70 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | -0.13 | -1.14% | 0.50% | 4.0% |
| 2 | -0.39 | -0.19 | -1.14% | 0.34% | 2.7% |
| 5 | -0.44 | -0.25 | -1.27% | 0.30% | 2.4% |
| 10 | -0.47 | -0.28 | -1.36% | 0.28% | 2.2% |
| 20 | -0.48 | -0.30 | -1.40% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.18 | 0.16 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.11 | 0.11 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 0.00 | -0.36 |
| 2013 | 0.93 | 0.41 | 0.03 |
| 2014 | 0.41 | -0.17 | -0.47 |
| 2015 | -0.18 | -0.20 | -0.44 |
| 2016 | 1.06 | 1.15 | 0.94 |
| 2017 | 0.29 | -1.19 | -1.48 |
| 2018 | -0.83 | -1.33 | -1.56 |
| 2019 | -0.36 | 0.16 | -0.02 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.04 | 0.29 |
