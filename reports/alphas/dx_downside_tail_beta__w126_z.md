# dx_downside_tail_beta__w126_z

Mean rank of (downside beta - beta) and minus coskewness, daily returns over W sessions [W=126, z].

Family D, catalogue idea V2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **0.19** |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | 0.49% / 0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.02 | -0.00 | 0.05 | -0.05 | -0.02 | 0.31 | -0.01 | 0.13 | 0.04 | -0.13 | -0.09 | 0.05 | -0.00 | 0.11 | 0.15 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.38 | -0.66% | 1.20% | 9.5% |
| 2 | 0.04 | 0.48 | 0.08% | 0.65% | 5.2% |
| 5 | 0.12 | 0.49 | 0.25% | 0.50% | 4.0% |
| 10 | 0.17 | 0.50 | 0.34% | 0.42% | 3.3% |
| 20 | 0.19 | 0.50 | 0.39% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.38 | 0.37 | 0.39 | 0.40 | 0.40 | 0.41 | 0.36 | 0.34 | 0.35 | 0.37 | 0.37 | 0.37 | 0.36 | 0.37 | 0.36 | 0.40 | 0.38 | 0.39 | 0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.07 | 0.51 | 0.13 |
| 2013 | 0.49 | 1.14 | 0.78 |
| 2014 | 0.40 | -0.05 | -0.44 |
| 2015 | 0.74 | 0.75 | 0.50 |
| 2016 | 0.68 | 0.27 | 0.05 |
| 2017 | 0.84 | 1.58 | 1.33 |
| 2018 | -0.32 | -0.82 | -1.18 |
| 2019 | 0.23 | 0.38 | 0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.44 | 0.36 |
