# dx_fund_accel__h80_z

Earnings acceleration: [(NI_q - NI_q-4) - (NI_q-1 - NI_q-5)] / market cap when the quarter's net income becomes available, held h sessions [h=80, z].

Family D, catalogue idea EA5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.46 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.43** |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.84% |
| long leg / short leg excess return a year | -0.60% / 0.75% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.00 | 0.01 | -0.04 | -0.01 | 0.10 | 0.01 | 0.03 | 0.00 | -0.06 | -0.14 | -0.02 | -0.06 | 0.05 | 0.03 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.07 | -0.94% | 0.84% | 6.7% |
| 2 | -0.48 | -0.05 | -1.04% | 0.69% | 5.5% |
| 5 | -0.47 | -0.06 | -1.03% | 0.64% | 5.1% |
| 10 | -0.47 | -0.09 | -1.05% | 0.60% | 4.8% |
| 20 | -0.53 | -0.17 | -1.18% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.01 | -0.00 | 0.01 | 0.01 | 0.01 | 0.00 | -0.01 | -0.03 | 0.00 | 0.02 | 0.02 | -0.00 | -0.04 | -0.04 | -0.05 | -0.03 | -0.04 | -0.04 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.47 | -0.15 | -0.71 |
| 2013 | 0.33 | 0.51 | -0.11 |
| 2014 | 0.04 | 0.43 | -0.12 |
| 2015 | 0.32 | 1.76 | 1.31 |
| 2016 | -0.02 | -0.12 | -0.52 |
| 2017 | 0.18 | 0.27 | -0.21 |
| 2018 | -0.14 | -2.93 | -3.55 |
| 2019 | 0.08 | 0.20 | -0.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.11 | 0.20 |
