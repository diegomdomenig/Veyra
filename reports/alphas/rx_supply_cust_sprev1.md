# rx_supply_cust_sprev1

Supplier vs its customers named in filings (sc): minus today's own-minus-customers log return spread (1-day reversion of the supply-chain spread).

Family B, catalogue idea B6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0101 |
| IC information ratio, annualised | 2.68 |
| IC t-stat (Newey-West, 10 lags) | 6.34 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.43 |
| Sharpe, gross, best half-life | 0.84 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 22.7% |
| cost-model cost a year | 4.85% |
| long leg / short leg excess return a year | 1.38% / 0.46% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 46% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.20 | 0.04 | -0.13 | -0.02 | 0.11 | -0.32 | -0.34 | -0.12 | -0.14 | 0.12 | 0.16 | 0.06 | 0.20 | -0.05 | 0.27 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.51 | 1.43 | -14.15% | 17.02% | 135.1% |
| 2 | -3.05 | 1.17 | -5.80% | 7.77% | 61.7% |
| 5 | -1.70 | 1.10 | -3.35% | 5.27% | 41.8% |
| 10 | -0.99 | 1.03 | -2.01% | 3.85% | 30.6% |
| 20 | -0.59 | 0.84 | -1.29% | 2.86% | 22.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.01 | 0.04 | 0.06 | 0.05 | -0.25 | -0.12 | -0.03 | -0.09 | 0.10 | 0.03 | -0.05 | 0.11 | 0.03 | 0.02 | -0.18 | -0.23 | 0.12 | 0.11 | -0.16 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 3.25 | 1.71 |
| 2013 | 1.33 | 1.18 | -0.51 |
| 2014 | 1.46 | -0.28 | -1.70 |
| 2015 | 1.31 | -0.28 | -1.92 |
| 2016 | 0.67 | 2.22 | 0.99 |
| 2017 | 0.57 | 0.16 | -1.35 |
| 2018 | 0.95 | -1.04 | -2.37 |
| 2019 | 1.31 | 0.97 | -0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 1.36 | 1.04 |
