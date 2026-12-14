# dx_auction_horizon_rev__w63_z

Conditioner K16: industry-relative reversal on a 1-day clock for low closing-auction share and a 5-day clock for high (share averaged over the W sessions before today) [W=63, z].

Family D, catalogue idea K16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 3.57 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.09** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 15.7% |
| cost-model cost a year | 3.33% |
| long leg / short leg excess return a year | 1.48% / 1.02% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.32 | 0.05 | -0.15 | -0.06 | 0.13 | -0.50 | -0.47 | -0.19 | -0.14 | 0.17 | 0.28 | 0.16 | 0.24 | -0.11 | 0.57 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.04 | 0.57 | -12.28% | 13.77% | 109.3% |
| 2 | -1.30 | 0.81 | -3.76% | 5.87% | 46.6% |
| 5 | -0.38 | 1.01 | -1.10% | 3.77% | 29.9% |
| 10 | 0.01 | 0.99 | 0.03% | 2.70% | 21.5% |
| 20 | 0.09 | 0.77 | 0.28% | 1.98% | 15.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.10 | 0.10 | 0.22 | 0.03 | 0.12 | 0.23 | 0.21 | 0.14 | 0.06 | 0.00 | 0.01 | 0.05 | 0.07 | -0.14 | 0.04 | 0.17 | 0.12 | -0.13 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | 2.64 | 1.86 |
| 2013 | 0.67 | 1.13 | 0.16 |
| 2014 | 1.05 | -0.45 | -1.10 |
| 2015 | 1.02 | -0.58 | -1.11 |
| 2016 | 0.27 | 2.36 | 1.67 |
| 2017 | 0.62 | 0.48 | -0.27 |
| 2018 | 0.75 | -0.36 | -1.05 |
| 2019 | 0.31 | 1.59 | 0.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.58 | 1.10 |
