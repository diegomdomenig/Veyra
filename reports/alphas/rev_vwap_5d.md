# rev_vwap_5d

Minus the 5-session VWAP-to-VWAP return.

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.61 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 13.0% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year | 0.55% / 0.57% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.33 | 0.07 | -0.07 | -0.03 | -0.57 | -0.40 | -0.26 | -0.15 | 0.21 | 0.54 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.50 | -0.61 | -8.88% | 7.08% | 56.2% |
| 2 | -1.34 | 0.31 | -3.53% | 4.09% | 32.4% |
| 5 | -0.55 | 0.61 | -1.51% | 2.93% | 23.3% |
| 10 | -0.25 | 0.58 | -0.74% | 2.20% | 17.5% |
| 20 | -0.23 | 0.34 | -0.77% | 1.64% | 13.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.15 | 0.14 | 0.25 | 0.25 | 0.20 | 0.14 | 0.18 | 0.08 | 0.07 | 0.02 | -0.15 | -0.10 | -0.14 | -0.17 | 0.04 | 0.15 | 0.04 | -0.10 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 2.26 | 1.63 |
| 2013 | 0.74 | 0.71 | 0.02 |
| 2014 | 0.42 | -1.21 | -1.74 |
| 2015 | 0.61 | -1.34 | -1.79 |
| 2016 | 0.06 | 1.98 | 1.39 |
| 2017 | 0.59 | 0.41 | -0.23 |
| 2018 | 0.28 | -0.53 | -1.08 |
| 2019 | -0.40 | 1.06 | 0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.23 | 0.59 |
