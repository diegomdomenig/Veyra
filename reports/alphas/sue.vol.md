# sue.vol

Standardised unexpected EPS (seasonal random walk over 8 quarters), for 63 sessions after the 10-Q/10-K that reported it.

Family D, catalogue idea D12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 2.16 |
| IC t-stat (Newey-West, 10 lags) | 6.01 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.89% / -0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | 0.02 | 0.03 | 0.04 | -0.05 | 0.47 | 0.05 | 0.23 | 0.09 | -0.20 | -0.21 | -0.02 | -0.15 | 0.17 | 0.29 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.50 | -0.46% | 0.78% | 6.2% |
| 2 | -0.31 | 0.33 | -0.35% | 0.48% | 3.8% |
| 5 | -0.34 | 0.25 | -0.40% | 0.44% | 3.5% |
| 10 | -0.34 | 0.23 | -0.40% | 0.41% | 3.3% |
| 20 | -0.31 | 0.21 | -0.37% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.51 | 0.49 | 0.47 | 0.45 | 0.47 | 0.48 | 0.46 | 0.45 | 0.45 | 0.45 | 0.47 | 0.46 | 0.42 | 0.41 | 0.40 | 0.38 | 0.37 | 0.35 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 0.09 | -0.55 |
| 2013 | 0.35 | -1.24 | -2.01 |
| 2014 | 0.44 | 0.02 | -0.79 |
| 2015 | 1.30 | 2.18 | 1.64 |
| 2016 | 0.19 | 0.42 | -0.18 |
| 2017 | 1.05 | 1.80 | 1.09 |
| 2018 | 0.39 | -0.54 | -1.13 |
| 2019 | 0.31 | -0.38 | -0.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.67 | 0.79 |
