# rx_fund_pmom12_1_sic_k25_xown

Comparator: SIC (k=25) peers' 12-1 month residual return, residualised on own 12-1.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -1.06 |
| IC t-stat (Newey-West, 10 lags) | -2.90 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.17% / -0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.08 | -0.16 | 0.01 | -0.02 | -0.01 | -0.82 | 0.01 | -0.30 | -0.07 | 0.19 | 0.26 | 0.15 | 0.26 | -0.13 | 0.72 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.16 | -2.14% | 1.40% | 11.1% |
| 2 | -0.43 | -0.14 | -1.34% | 0.65% | 5.2% |
| 5 | -0.36 | -0.12 | -1.10% | 0.47% | 3.8% |
| 10 | -0.32 | -0.11 | -0.99% | 0.39% | 3.1% |
| 20 | -0.29 | -0.10 | -0.89% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.43 | -0.41 | -0.43 | -0.43 | -0.44 | -0.43 | -0.41 | -0.42 | -0.38 | -0.38 | -0.38 | -0.38 | -0.37 | -0.34 | -0.35 | -0.37 | -0.35 | -0.34 | -0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.53 | -0.54 | -0.73 |
| 2013 | -0.30 | 0.20 | -0.05 |
| 2014 | -0.26 | 1.22 | 0.97 |
| 2015 | -1.50 | -1.27 | -1.43 |
| 2016 | 0.20 | 0.52 | 0.31 |
| 2017 | -0.64 | -0.84 | -1.04 |
| 2018 | -0.41 | 0.29 | 0.09 |
| 2019 | -0.09 | 0.22 | 0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.60 | -0.35 |
