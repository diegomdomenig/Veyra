# ebit_ev

TTM operating income over enterprise value (market cap + long-term debt - cash).

Family D, catalogue idea D1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.13 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | -0.19 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -0.53% / -0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 73% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | -0.30 | 0.08 | -0.04 | -0.15 | -0.54 | -0.00 | -0.33 | 0.10 | 0.28 | 0.21 | 0.65 | 0.29 | -0.20 | 0.69 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.14 | -1.16% | 0.50% | 4.0% |
| 2 | -0.39 | -0.19 | -1.14% | 0.34% | 2.7% |
| 5 | -0.44 | -0.25 | -1.27% | 0.30% | 2.4% |
| 10 | -0.47 | -0.28 | -1.36% | 0.28% | 2.2% |
| 20 | -0.48 | -0.30 | -1.39% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.18 | 0.16 | 0.15 | 0.14 | 0.15 | 0.13 | 0.13 | 0.13 | 0.11 | 0.11 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | -0.18 | -0.46 |
| 2013 | 0.94 | 0.42 | 0.13 |
| 2014 | 0.39 | -0.20 | -0.43 |
| 2015 | -0.18 | -0.30 | -0.49 |
| 2016 | 1.09 | 1.12 | 0.95 |
| 2017 | 0.31 | -1.19 | -1.41 |
| 2018 | -0.83 | -1.42 | -1.60 |
| 2019 | -0.40 | 0.05 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.04 | 0.30 |
