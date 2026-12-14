# dx_uncertainty_beta__w126_rank

Minus the 126-session beta of the market-residual return on daily log changes in the economic policy uncertainty index (USEPUINDXD, as published; ALFRED backfill before 2014) [w=126, rank].

Family D, catalogue idea R7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.07% / 0.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 69% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.00 | 0.02 | -0.07 | -0.07 | 0.01 | -0.01 | -0.09 | 0.06 | -0.04 | 0.06 | 0.03 | 0.08 | -0.03 | 0.03 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | -0.26 | -1.43% | 0.89% | 7.0% |
| 2 | -0.76 | -0.30 | -1.05% | 0.47% | 3.7% |
| 5 | -0.61 | -0.23 | -0.85% | 0.35% | 2.8% |
| 10 | -0.45 | -0.11 | -0.62% | 0.30% | 2.3% |
| 20 | -0.21 | 0.11 | -0.29% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.11 | 0.11 | 0.10 | 0.11 | 0.10 | 0.10 | 0.09 | 0.11 | 0.15 | 0.16 | 0.13 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | -0.44 | -0.93 | -1.27 |
| 2015 | 0.35 | 1.33 | 1.01 |
| 2016 | 0.83 | 1.16 | 0.79 |
| 2017 | -0.07 | 0.14 | -0.27 |
| 2018 | -0.05 | -1.70 | -2.09 |
| 2019 | -0.04 | 0.01 | -0.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.35 | 0.14 |
