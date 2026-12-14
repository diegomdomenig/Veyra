# dx_auction_horizon_rev__w21_rank

Conditioner K16: industry-relative reversal on a 1-day clock for low closing-auction share and a 5-day clock for high (share averaged over the W sessions before today) [W=21, rank].

Family D, catalogue idea K16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, best half-life | 0.88 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 16.8% |
| cost-model cost a year | 3.20% |
| long leg / short leg excess return a year | 1.58% / 1.01% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.31 | 0.03 | -0.13 | -0.05 | 0.13 | -0.52 | -0.44 | -0.20 | -0.13 | 0.17 | 0.27 | 0.18 | 0.23 | -0.10 | 0.56 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.49 | 0.75 | -10.81% | 12.36% | 98.1% |
| 2 | -1.32 | 1.15 | -3.26% | 5.86% | 46.5% |
| 5 | -0.35 | 1.30 | -0.88% | 3.92% | 31.1% |
| 10 | 0.04 | 1.21 | 0.10% | 2.87% | 22.8% |
| 20 | 0.07 | 0.88 | 0.22% | 2.11% | 16.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.15 | 0.14 | 0.24 | 0.05 | 0.12 | 0.21 | 0.21 | 0.15 | 0.03 | 0.02 | 0.09 | 0.06 | 0.05 | -0.16 | -0.01 | 0.17 | 0.12 | -0.11 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.52 | 2.54 | 1.66 |
| 2013 | 0.69 | 2.10 | 0.92 |
| 2014 | 0.93 | -0.50 | -1.27 |
| 2015 | 0.92 | -0.84 | -1.47 |
| 2016 | 0.36 | 2.33 | 1.52 |
| 2017 | 0.64 | 0.57 | -0.32 |
| 2018 | 0.76 | 0.04 | -0.71 |
| 2019 | 0.28 | 1.75 | 0.99 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.62 | 1.05 |
