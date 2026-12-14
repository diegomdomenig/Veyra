# dx_auction_horizon_rev

Conditioner K16: industry-relative reversal on a 1-day clock for low closing-auction share and a 5-day clock for high (share averaged over the W sessions before today) [W=63, rank].

Family D, catalogue idea K16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 3.57 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.93 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 16.7% |
| cost-model cost a year | 3.12% |
| long leg / short leg excess return a year | 1.54% / 1.14% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.31 | 0.04 | -0.13 | -0.04 | 0.13 | -0.52 | -0.45 | -0.20 | -0.14 | 0.17 | 0.27 | 0.17 | 0.23 | -0.10 | 0.56 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.49 | 0.79 | -10.71% | 12.35% | 98.0% |
| 2 | -1.33 | 1.16 | -3.26% | 5.84% | 46.3% |
| 5 | -0.36 | 1.31 | -0.89% | 3.91% | 31.0% |
| 10 | 0.05 | 1.23 | 0.12% | 2.86% | 22.7% |
| 20 | 0.11 | 0.93 | 0.33% | 2.11% | 16.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.14 | 0.13 | 0.25 | 0.04 | 0.12 | 0.21 | 0.22 | 0.16 | 0.03 | 0.04 | 0.06 | 0.06 | 0.07 | -0.15 | 0.00 | 0.18 | 0.12 | -0.12 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 2.68 | 1.77 |
| 2013 | 0.67 | 1.99 | 0.81 |
| 2014 | 1.03 | -0.46 | -1.25 |
| 2015 | 1.08 | -0.54 | -1.19 |
| 2016 | 0.38 | 2.26 | 1.44 |
| 2017 | 0.61 | 0.45 | -0.44 |
| 2018 | 0.77 | -0.12 | -0.89 |
| 2019 | 0.30 | 1.98 | 1.21 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.61 | 1.10 |
