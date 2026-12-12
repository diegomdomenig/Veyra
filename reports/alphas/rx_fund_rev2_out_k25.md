# rx_fund_rev2_out_k25

Fundamental kNN (k=25) peers in other SICs only: revert the 2-day own-minus-peer residual spread.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 4.32 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, best half-life | 1.07 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 21.1% |
| cost-model cost a year | 4.19% |
| long leg / short leg excess return a year | 1.94% / 1.10% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.32 | 0.04 | -0.14 | -0.04 | 0.11 | -0.51 | -0.46 | -0.21 | -0.14 | 0.16 | 0.27 | 0.17 | 0.25 | -0.10 | 0.56 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.54 | 1.22 | -9.68% | 12.04% | 95.6% |
| 2 | -1.61 | 1.58 | -3.72% | 7.11% | 56.4% |
| 5 | -0.44 | 1.70 | -1.06% | 4.90% | 38.9% |
| 10 | 0.01 | 1.51 | 0.02% | 3.61% | 28.7% |
| 20 | 0.05 | 1.07 | 0.15% | 2.66% | 21.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.18 | 0.17 | 0.05 | -0.02 | 0.14 | 0.29 | 0.22 | -0.04 | -0.02 | 0.17 | 0.13 | -0.01 | -0.24 | -0.22 | 0.02 | 0.10 | 0.05 | -0.04 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.79 | 2.89 | 1.77 |
| 2013 | 0.68 | 2.61 | 1.22 |
| 2014 | 0.83 | -0.43 | -1.38 |
| 2015 | 1.15 | -0.75 | -1.54 |
| 2016 | 0.53 | 2.87 | 1.83 |
| 2017 | 0.55 | 1.07 | -0.12 |
| 2018 | 1.15 | 0.12 | -0.88 |
| 2019 | 0.21 | 1.24 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.67 | 1.12 |
