# rx_event_rating_own13f_63

13F common-ownership peers: mean net analyst upgrades (Benzinga headlines) over 63 sessions (propagate).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.77 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, best half-life | 0.83 |
| **Sharpe, net of 5 bps/side** | **0.33** |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.64% / 0.29% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | 0.01 | -0.04 | -0.02 | 0.01 | -0.03 | 0.01 | -0.08 | -0.01 | 0.01 | -0.01 | 0.05 | -0.00 | -0.05 | 0.02 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.42 | -1.06% | 1.31% | 10.4% |
| 2 | -0.32 | 0.53 | -0.35% | 0.73% | 5.8% |
| 5 | -0.07 | 0.60 | -0.08% | 0.55% | 4.3% |
| 10 | 0.13 | 0.71 | 0.15% | 0.44% | 3.5% |
| 20 | 0.33 | 0.83 | 0.37% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.10 | 0.11 | 0.11 | 0.13 | 0.08 | 0.09 | 0.07 | 0.08 | 0.07 | 0.10 | 0.11 | 0.12 | 0.15 | 0.15 | 0.15 | 0.14 | 0.15 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.11 | 1.79 | 1.32 |
| 2014 | 0.30 | -0.33 | -0.99 |
| 2015 | 0.31 | 2.29 | 1.74 |
| 2016 | -0.20 | 0.61 | 0.08 |
| 2017 | -0.01 | -1.35 | -1.90 |
| 2018 | 0.06 | 1.94 | 1.34 |
| 2019 | -0.10 | 1.52 | 1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.14 | 0.13 |
