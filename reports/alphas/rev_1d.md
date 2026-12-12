# rev_1d

Minus today's return (baseline daily reversal).

Family A, catalogue idea A; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0093 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 4.50 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 28.5% |
| cost-model cost a year | 5.97% |
| long leg / short leg excess return a year | 1.10% / 0.96% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.31 | 0.06 | -0.12 | -0.06 | 0.10 | -0.50 | -0.52 | -0.19 | -0.15 | 0.15 | 0.25 | 0.16 | 0.24 | -0.09 | 0.59 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.01 | 1.04 | -14.85% | 17.17% | 136.2% |
| 2 | -2.47 | 1.34 | -6.64% | 10.00% | 79.4% |
| 5 | -1.21 | 1.31 | -3.39% | 6.80% | 54.0% |
| 10 | -0.69 | 1.07 | -2.03% | 4.95% | 39.3% |
| 20 | -0.55 | 0.63 | -1.79% | 3.59% | 28.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.93 | 0.14 | 0.03 | 0.12 | -0.14 | -0.02 | 0.10 | 0.11 | 0.04 | -0.11 | 0.02 | 0.22 | 0.03 | 0.03 | -0.24 | -0.24 | 0.08 | 0.17 | -0.12 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | 2.26 | 0.91 |
| 2013 | 0.69 | 1.02 | -0.41 |
| 2014 | 1.33 | -0.62 | -1.68 |
| 2015 | 1.53 | -0.48 | -1.45 |
| 2016 | 1.02 | 1.68 | 0.55 |
| 2017 | 0.85 | 0.70 | -0.68 |
| 2018 | 0.87 | -0.18 | -1.32 |
| 2019 | 0.91 | 1.22 | 0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 1.07 | 1.38 |
