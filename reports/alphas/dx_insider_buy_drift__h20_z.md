# dx_insider_buy_drift__h20_z

Filtered open-market insider purchases (>= $250k, $100k for CEO/CFO; no plan flag; no pure 10% holders), +1 from the Form 4's known session, linear decay over h sessions, summed over events [h=20, z].

Family D, catalogue idea IN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0041 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.86 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | 0.13 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | -0.53% / 0.80% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.11 | -0.06 | -0.10 | -0.02 | 0.08 | -0.30 | -0.05 | -0.10 | 0.00 | 0.09 | 0.16 | 0.06 | 0.17 | -0.04 | 0.13 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.17 | -2.67% | 1.94% | 15.4% |
| 2 | -0.42 | 0.05 | -1.33% | 1.24% | 9.9% |
| 5 | -0.29 | 0.15 | -0.80% | 0.96% | 7.6% |
| 10 | -0.23 | 0.17 | -0.56% | 0.72% | 5.7% |
| 20 | -0.22 | 0.13 | -0.49% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.41 | 0.39 | 0.30 | 0.28 | 0.28 | 0.30 | 0.37 | 0.37 | 0.42 | 0.43 | 0.35 | 0.32 | 0.44 | 0.54 | 0.47 | 0.51 | 0.41 | 0.45 | 0.36 | 0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.02 | -1.71 | -2.08 |
| 2013 | 0.20 | 1.94 | 1.57 |
| 2014 | 1.43 | -0.46 | -0.82 |
| 2015 | 0.25 | -1.21 | -1.53 |
| 2016 | -0.36 | 1.10 | 0.78 |
| 2017 | 0.18 | -0.12 | -0.43 |
| 2018 | -0.46 | 0.01 | -0.38 |
| 2019 | 1.05 | 1.49 | 1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.52 | 0.39 |
