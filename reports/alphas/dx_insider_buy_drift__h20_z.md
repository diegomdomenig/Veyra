# dx_insider_buy_drift__h20_z

Filtered open-market insider purchases (>= $250k, $100k for CEO/CFO; no plan flag; no pure 10% holders), +1 from the Form 4's known session, linear decay over h sessions, summed over events [h=20, z].

Family D, catalogue idea IN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0089 / 1.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.42 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.47% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year | -0.29% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.10 | -0.06 | -0.09 | -0.01 | 0.05 | -0.29 | -0.04 | -0.10 | 0.00 | 0.08 | 0.15 | 0.06 | 0.16 | -0.04 | 0.12 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.15 | -2.91% | 2.08% | 16.5% |
| 2 | -0.71 | -0.21 | -2.41% | 1.47% | 11.7% |
| 5 | -0.46 | 0.01 | -1.33% | 1.11% | 8.8% |
| 10 | -0.26 | 0.16 | -0.66% | 0.82% | 6.5% |
| 20 | -0.20 | 0.15 | -0.47% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.39 | 0.34 | 0.29 | 0.29 | 0.31 | 0.35 | 0.37 | 0.47 | 0.53 | 0.63 | 0.56 | 0.62 | 0.59 | 0.56 | 0.54 | 0.44 | 0.43 | 0.36 | 0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.95 | -1.31 | -1.70 |
| 2013 | -0.03 | 1.82 | 1.43 |
| 2014 | 0.80 | -0.85 | -1.22 |
| 2015 | 0.42 | -0.81 | -1.13 |
| 2016 | -0.26 | 1.04 | 0.72 |
| 2017 | 0.38 | 0.04 | -0.28 |
| 2018 | -0.28 | -0.03 | -0.43 |
| 2019 | 0.89 | 1.42 | 1.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.51 | 0.25 |
