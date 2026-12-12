# rx_fund_rev1_sic_k10

Comparator: SIC links (k=10) peers: revert the 1-day own-minus-peer residual spread.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 4.67 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **-0.53** |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -1.37 |
| annual return, net of 5 bps | -1.58% |
| daily turnover | 29.6% |
| cost-model cost a year | 6.20% |
| long leg / short leg excess return a year | 1.40% / 1.01% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.32 | 0.04 | -0.13 | -0.05 | 0.14 | -0.46 | -0.51 | -0.17 | -0.15 | 0.15 | 0.27 | 0.14 | 0.24 | -0.10 | 0.57 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.06 | 0.96 | -14.99% | 16.78% | 133.2% |
| 2 | -2.95 | 1.26 | -7.28% | 10.16% | 80.6% |
| 5 | -1.46 | 1.35 | -3.76% | 6.98% | 55.4% |
| 10 | -0.79 | 1.20 | -2.12% | 5.11% | 40.6% |
| 20 | -0.53 | 0.82 | -1.58% | 3.74% | 29.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.02 | 0.02 | 0.11 | -0.10 | -0.02 | 0.14 | 0.09 | 0.06 | -0.05 | 0.02 | 0.24 | 0.02 | -0.04 | -0.19 | -0.12 | 0.04 | 0.14 | -0.12 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.45 | 2.26 | 0.75 |
| 2013 | 0.78 | 1.50 | -0.39 |
| 2014 | 1.20 | -0.36 | -1.57 |
| 2015 | 1.30 | -0.48 | -1.59 |
| 2016 | 0.60 | 2.28 | 0.92 |
| 2017 | 0.48 | 0.59 | -0.89 |
| 2018 | 0.79 | 0.22 | -1.12 |
| 2019 | 0.76 | 1.21 | -0.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.85 | 1.20 |
