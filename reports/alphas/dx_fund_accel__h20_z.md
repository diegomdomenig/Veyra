# dx_fund_accel__h20_z

Earnings acceleration: [(NI_q - NI_q-4) - (NI_q-1 - NI_q-5)] / market cap when the quarter's net income becomes available, held h sessions [h=20, z].

Family D, catalogue idea EA5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year | -0.27% / 0.88% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.02 | -0.01 | 0.00 | -0.00 | 0.14 | 0.02 | 0.05 | 0.03 | -0.07 | -0.11 | -0.05 | -0.07 | 0.01 | 0.04 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.74 | -1.72% | 3.19% | 25.3% |
| 2 | -0.47 | 0.60 | -0.99% | 2.01% | 16.0% |
| 5 | -0.28 | 0.63 | -0.52% | 1.46% | 11.6% |
| 10 | -0.26 | 0.51 | -0.44% | 1.05% | 8.3% |
| 20 | -0.25 | 0.38 | -0.41% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.01 | 0.05 | 0.03 | -0.02 | -0.07 | -0.04 | -0.03 | -0.02 | 0.02 | 0.03 | -0.07 | -0.08 | -0.18 | -0.14 | -0.07 | -0.05 | -0.01 | 0.03 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.57 | 0.34 | -0.32 |
| 2013 | 0.72 | -0.60 | -1.38 |
| 2014 | 0.02 | 0.04 | -0.64 |
| 2015 | 0.25 | 1.92 | 1.38 |
| 2016 | 0.02 | 0.81 | 0.27 |
| 2017 | -0.01 | 0.78 | 0.12 |
| 2018 | 0.46 | -0.91 | -1.64 |
| 2019 | 0.04 | -0.02 | -0.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.10 | 0.26 |
