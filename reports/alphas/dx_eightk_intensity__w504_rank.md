# dx_eightk_intensity__w504_rank

Minus the number of 8-K filings in the last w sessions (size and industry are removed by the default neutralisation) [w=504, rank].

Family D, catalogue idea FB3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.11 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, best half-life | 0.55 |
| **Sharpe, net of 5 bps/side** | **0.15** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.31% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.07 | 0.11 | 0.02 | -0.07 | 0.14 | 0.10 | 0.09 | 0.02 | -0.08 | -0.31 | -0.05 | -0.38 | 0.04 | 0.21 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.53 | 0.10% | 0.32% | 2.6% |
| 2 | 0.15 | 0.55 | 0.19% | 0.25% | 2.0% |
| 5 | 0.14 | 0.53 | 0.18% | 0.23% | 1.9% |
| 10 | 0.13 | 0.50 | 0.16% | 0.22% | 1.8% |
| 20 | 0.11 | 0.48 | 0.13% | 0.22% | 1.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.17 | -1.17 | -1.58 |
| 2013 | -0.42 | -0.92 | -1.35 |
| 2014 | 0.18 | 1.10 | 0.68 |
| 2015 | 0.45 | 2.23 | 1.85 |
| 2016 | -0.05 | 0.25 | -0.12 |
| 2017 | 0.10 | 0.93 | 0.46 |
| 2018 | 0.42 | 1.61 | 1.22 |
| 2019 | 0.22 | 0.18 | -0.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.04 | -0.06 |
