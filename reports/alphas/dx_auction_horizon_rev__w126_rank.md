# dx_auction_horizon_rev__w126_rank

Conditioner K16: industry-relative reversal on a 1-day clock for low closing-auction share and a 5-day clock for high (share averaged over the W sessions before today) [W=126, rank].

Family D, catalogue idea K16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 3.57 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.94 |
| **Sharpe, net of 5 bps/side** | **0.13** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 16.7% |
| cost-model cost a year | 3.07% |
| long leg / short leg excess return a year | 1.55% / 1.17% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.31 | 0.03 | -0.14 | -0.04 | 0.13 | -0.50 | -0.45 | -0.20 | -0.13 | 0.17 | 0.26 | 0.18 | 0.22 | -0.10 | 0.55 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.51 | 0.81 | -10.69% | 12.36% | 98.1% |
| 2 | -1.30 | 1.21 | -3.14% | 5.81% | 46.1% |
| 5 | -0.33 | 1.35 | -0.81% | 3.89% | 30.9% |
| 10 | 0.07 | 1.25 | 0.18% | 2.85% | 22.6% |
| 20 | 0.13 | 0.94 | 0.37% | 2.10% | 16.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.18 | 0.16 | 0.25 | 0.04 | 0.13 | 0.22 | 0.21 | 0.14 | 0.05 | 0.06 | 0.06 | 0.06 | 0.06 | -0.15 | 0.01 | 0.17 | 0.08 | -0.12 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 2.32 | 1.41 |
| 2013 | 0.65 | 2.15 | 0.97 |
| 2014 | 1.06 | -0.49 | -1.25 |
| 2015 | 1.06 | -0.55 | -1.20 |
| 2016 | 0.39 | 2.21 | 1.38 |
| 2017 | 0.62 | 0.30 | -0.57 |
| 2018 | 0.80 | 0.33 | -0.46 |
| 2019 | 0.33 | 2.09 | 1.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.62 | 1.11 |
