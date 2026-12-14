# dx_legal_item3_growth__h252_rank

Legal proceedings growth: minus (rank of the log change in Item 3 words + rank of the change in its litigious-word share) against the previous 10-K, held h sessions [h=252, rank].

Family D, catalogue idea TX3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.44 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.19 |
| **Sharpe, net of 5 bps/side** | **-0.64** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.17% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | -0.08 | 0.08 | -0.01 | -0.09 | -0.06 | 0.07 | 0.00 | 0.06 | 0.03 | 0.01 | 0.10 | 0.04 | -0.07 | 0.04 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | -0.24 | -0.89% | 0.37% | 2.9% |
| 2 | -0.69 | -0.20 | -0.78% | 0.30% | 2.3% |
| 5 | -0.65 | -0.18 | -0.74% | 0.28% | 2.2% |
| 10 | -0.64 | -0.19 | -0.73% | 0.27% | 2.1% |
| 20 | -0.66 | -0.22 | -0.75% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.01 | 0.00 | 0.01 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | 0.00 | 0.01 | -0.00 | -0.01 | -0.02 | -0.02 | -0.02 | -0.01 | -0.01 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.33 | -1.06 | -1.57 |
| 2013 | -0.15 | -0.66 | -1.15 |
| 2014 | -0.16 | -0.36 | -0.84 |
| 2015 | -0.14 | -0.13 | -0.55 |
| 2016 | 0.08 | 0.15 | -0.28 |
| 2017 | 0.17 | 0.37 | -0.13 |
| 2018 | 0.12 | -1.00 | -1.48 |
| 2019 | 0.15 | 0.90 | 0.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.05 | 0.03 |
