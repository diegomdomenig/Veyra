# dx_inst_persistence_flip__n8_rank

Institutional demand: z of the last quarter's change in 13F ownership share minus z of the 8-quarter change before it [n=8, rank].

Family D, catalogue idea O10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, best half-life | 0.57 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 5.2% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year | 0.63% / 0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | 0.06 | 0.01 | -0.02 | 0.00 | 0.30 | -0.10 | -0.00 | 0.04 | -0.09 | -0.05 | 0.01 | -0.04 | 0.01 | 0.12 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.69 | -0.65% | 1.69% | 13.4% |
| 2 | 0.04 | 0.65 | 0.08% | 0.86% | 6.8% |
| 5 | 0.07 | 0.57 | 0.13% | 0.66% | 5.2% |
| 10 | -0.03 | 0.41 | -0.06% | 0.56% | 4.5% |
| 20 | -0.09 | 0.31 | -0.17% | 0.50% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.25 | 0.27 | 0.29 | 0.29 | 0.30 | 0.23 | 0.25 | 0.29 | 0.27 | 0.25 | 0.24 | 0.19 | 0.17 | 0.14 | 0.13 | 0.16 | 0.13 | 0.07 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 0.82 | 0.26 |
| 2013 | 0.45 | 1.16 | 0.48 |
| 2014 | -0.02 | -0.19 | -0.69 |
| 2015 | 0.53 | 2.45 | 1.97 |
| 2016 | 0.65 | 1.17 | 0.76 |
| 2017 | 0.15 | -0.74 | -1.24 |
| 2018 | 0.13 | -0.65 | -1.14 |
| 2019 | 0.47 | 0.51 | 0.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.28 | 0.39 |
