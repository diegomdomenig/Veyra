# dx_device_clearance_flow__w126_rank

Device clearance flow: log(1 + 510(k) clearances + 5 x original PMAs over the last w sessions) minus log(1 + the mean over the 3 windows before); device makers only [w=126, rank].

Family D, catalogue idea HC6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.42 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, best half-life | 0.10 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 3.96% / -3.54% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 5% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | 0.01 | -0.03 | -0.00 | -0.00 | -0.04 | 0.00 | -0.03 | 0.05 | 0.03 | 0.05 | 0.04 | 0.01 | 0.01 | 0.01 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.20 | -0.36% | 0.97% | 7.7% |
| 2 | -0.14 | 0.07 | -0.54% | 0.57% | 4.6% |
| 5 | -0.09 | 0.09 | -0.36% | 0.48% | 3.8% |
| 10 | -0.07 | 0.10 | -0.28% | 0.43% | 3.4% |
| 20 | -0.06 | 0.10 | -0.23% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.30 | -0.41 | -0.41 | -0.39 | -0.12 | -0.30 | -0.23 | -0.20 | -0.24 | -0.09 | -0.26 | -0.20 | -0.15 | -0.04 | -0.09 | -0.04 | -0.07 | -0.11 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | -0.27 | -0.44 |
| 2013 | nan | -1.60 | -1.78 |
| 2014 | -1.80 | -0.24 | -0.41 |
| 2015 | -1.15 | 0.35 | 0.20 |
| 2016 | -3.11 | 0.33 | 0.18 |
| 2017 | 0.38 | -0.71 | -0.87 |
| 2018 | -1.17 | 0.46 | 0.32 |
| 2019 | 1.99 | 1.87 | 1.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |
