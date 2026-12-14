# dx_downside_tail_beta__w126_rank

Mean rank of (downside beta - beta) and minus coskewness, daily returns over W sessions [W=126, rank].

Family D, catalogue idea V2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.95 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, best half-life | 0.49 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.48% / 0.49% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | -0.00 | 0.05 | -0.05 | -0.02 | 0.31 | -0.01 | 0.13 | 0.04 | -0.13 | -0.09 | 0.04 | -0.01 | 0.11 | 0.15 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.37 | -0.72% | 1.22% | 9.7% |
| 2 | 0.02 | 0.47 | 0.04% | 0.66% | 5.2% |
| 5 | 0.11 | 0.48 | 0.22% | 0.50% | 4.0% |
| 10 | 0.15 | 0.49 | 0.30% | 0.42% | 3.3% |
| 20 | 0.18 | 0.49 | 0.36% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.37 | 0.37 | 0.38 | 0.39 | 0.39 | 0.41 | 0.36 | 0.33 | 0.35 | 0.37 | 0.37 | 0.36 | 0.36 | 0.36 | 0.36 | 0.39 | 0.38 | 0.39 | 0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 0.50 | 0.12 |
| 2013 | 0.45 | 1.12 | 0.74 |
| 2014 | 0.40 | -0.06 | -0.45 |
| 2015 | 0.75 | 0.76 | 0.50 |
| 2016 | 0.66 | 0.26 | 0.03 |
| 2017 | 0.85 | 1.60 | 1.34 |
| 2018 | -0.31 | -0.83 | -1.19 |
| 2019 | 0.23 | 0.36 | -0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.43 | 0.36 |
