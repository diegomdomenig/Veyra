# dx_redaction_ct_order__w504_rank

Minus the number of confidential-treatment orders (CT ORDER) in the last w sessions (the short-interest interaction is left out: short interest starts in 2017-12) [w=504, rank].

Family D, catalogue idea FB8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.81 |
| Sharpe, gross, best half-life | -0.81 |
| **Sharpe, net of 5 bps/side** | **-1.02** |
| Sharpe, net, traded one session later | -1.01 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -2.50% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | -0.32% / -1.68% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.06 | -0.22 | 0.14 | -0.12 | -0.20 | -0.44 | -0.03 | -0.42 | 0.16 | 0.19 | 0.28 | 0.39 | 0.38 | -0.25 | 0.49 | -1.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | -0.81 | -2.57% | 0.32% | 2.6% |
| 2 | -1.02 | -0.81 | -2.50% | 0.28% | 2.2% |
| 5 | -1.03 | -0.82 | -2.51% | 0.26% | 2.1% |
| 10 | -1.04 | -0.83 | -2.52% | 0.26% | 2.1% |
| 20 | -1.05 | -0.85 | -2.55% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.10 | -0.10 | -0.10 | -0.10 | -0.09 | -0.08 | -0.09 | -0.10 | -0.11 | -0.11 | -0.11 | -0.12 | -0.13 | -0.14 | -0.13 | -0.13 | -0.13 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | -0.90 | -1.21 |
| 2013 | -0.22 | -2.78 | -3.09 |
| 2014 | -1.07 | -2.44 | -2.69 |
| 2015 | -0.75 | -1.24 | -1.41 |
| 2016 | 0.38 | 1.34 | 1.17 |
| 2017 | -0.04 | -1.89 | -2.12 |
| 2018 | 0.34 | -0.14 | -0.39 |
| 2019 | 0.35 | -0.25 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.07 | -0.05 |
