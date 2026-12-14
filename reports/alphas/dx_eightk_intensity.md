# dx_eightk_intensity

Minus the number of 8-K filings in the last w sessions (size and industry are removed by the default neutralisation) [w=252, rank].

Family D, catalogue idea FB3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.14% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.05 | 0.11 | 0.01 | -0.10 | 0.11 | 0.09 | 0.05 | 0.03 | -0.07 | -0.26 | -0.04 | -0.34 | 0.04 | 0.18 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.44 | -0.13% | 0.43% | 3.4% |
| 2 | 0.02 | 0.47 | 0.02% | 0.31% | 2.4% |
| 5 | 0.02 | 0.44 | 0.03% | 0.27% | 2.1% |
| 10 | -0.01 | 0.40 | -0.01% | 0.25% | 2.0% |
| 20 | -0.06 | 0.33 | -0.07% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.16 | -1.04 | -1.47 |
| 2013 | -0.34 | -1.05 | -1.51 |
| 2014 | 0.09 | 0.87 | 0.41 |
| 2015 | 0.31 | 1.99 | 1.60 |
| 2016 | 0.04 | 0.61 | 0.24 |
| 2017 | 0.01 | 0.52 | 0.01 |
| 2018 | 0.38 | 1.38 | 0.97 |
| 2019 | 0.20 | -0.03 | -0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.03 | -0.09 |
