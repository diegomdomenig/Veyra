# dx_downside_tail_beta__w504_rank

Mean rank of (downside beta - beta) and minus coskewness, daily returns over W sessions [W=504, rank].

Family D, catalogue idea V2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.44 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.35** |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.74% / 0.47% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.07 | -0.15 | 0.08 | -0.07 | -0.05 | 0.08 | -0.04 | 0.17 | 0.07 | 0.00 | 0.02 | 0.12 | 0.12 | 0.08 | 0.15 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.62 | 0.30% | 0.64% | 5.1% |
| 2 | 0.32 | 0.66 | 0.61% | 0.38% | 3.1% |
| 5 | 0.35 | 0.65 | 0.67% | 0.32% | 2.5% |
| 10 | 0.35 | 0.64 | 0.65% | 0.29% | 2.3% |
| 20 | 0.32 | 0.60 | 0.59% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.33 | 0.32 | 0.31 | 0.30 | 0.30 | 0.29 | 0.30 | 0.30 | 0.29 | 0.30 | 0.31 | 0.30 | 0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.35 | -1.17 | -1.50 |
| 2013 | 0.68 | 1.32 | 0.93 |
| 2014 | 0.04 | 0.43 | 0.10 |
| 2015 | -0.01 | 0.56 | 0.24 |
| 2016 | 0.80 | 0.62 | 0.40 |
| 2017 | 1.17 | 1.77 | 1.53 |
| 2018 | -0.17 | 0.02 | -0.32 |
| 2019 | 0.48 | 1.55 | 1.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.56 | 0.31 |
