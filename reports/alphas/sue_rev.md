# sue_rev

Standardised unexpected revenue (seasonal random walk over 8 quarters), for 63 sessions after the filing.

Family D, catalogue idea D12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0085 |
| IC information ratio, annualised | 1.88 |
| IC t-stat (Newey-West, 10 lags) | 4.99 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | 0.84 |
| **Sharpe, net of 5 bps/side** | **0.60** |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 1.61% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 75% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.17 | -0.02 | 0.07 | 0.12 | 0.59 | 0.03 | 0.46 | -0.03 | -0.30 | -0.38 | -0.25 | -0.39 | 0.42 | 0.68 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.64 | 0.44% | 0.77% | 6.1% |
| 2 | 0.56 | 0.83 | 1.25% | 0.35% | 2.8% |
| 5 | 0.59 | 0.84 | 1.31% | 0.31% | 2.5% |
| 10 | 0.60 | 0.84 | 1.33% | 0.29% | 2.3% |
| 20 | 0.58 | 0.82 | 1.30% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.85 | 0.86 | 0.88 | 0.87 | 0.86 | 0.89 | 0.88 | 0.87 | 0.88 | 0.89 | 0.88 | 0.85 | 0.85 | 0.85 | 0.83 | 0.83 | 0.82 | 0.82 | 0.83 | 0.82 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.73 | 0.31 | 0.02 |
| 2013 | 0.14 | -0.51 | -0.84 |
| 2014 | 0.81 | 2.22 | 1.90 |
| 2015 | 1.68 | 2.06 | 1.86 |
| 2016 | -0.39 | -1.48 | -1.68 |
| 2017 | 1.63 | 2.52 | 2.26 |
| 2018 | 1.46 | 2.46 | 2.20 |
| 2019 | 0.75 | -0.10 | -0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.04 | 0.81 | 0.75 |
