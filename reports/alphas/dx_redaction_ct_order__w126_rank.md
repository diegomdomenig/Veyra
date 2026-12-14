# dx_redaction_ct_order__w126_rank

Minus the number of confidential-treatment orders (CT ORDER) in the last w sessions (the short-interest interaction is left out: short interest starts in 2017-12) [w=126, rank].

Family D, catalogue idea FB8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.70 |
| Sharpe, gross, best half-life | -0.70 |
| **Sharpe, net of 5 bps/side** | **-0.92** |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -2.78% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year | -0.03% / -2.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.22 | 0.11 | -0.10 | -0.13 | -0.36 | -0.02 | -0.35 | 0.13 | 0.19 | 0.25 | 0.32 | 0.33 | -0.20 | 0.34 | -1.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.70 | -2.90% | 0.52% | 4.1% |
| 2 | -0.92 | -0.70 | -2.78% | 0.41% | 3.3% |
| 5 | -0.93 | -0.72 | -2.79% | 0.37% | 3.0% |
| 10 | -0.95 | -0.75 | -2.86% | 0.35% | 2.8% |
| 20 | -0.98 | -0.79 | -2.93% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.10 | -0.09 | -0.08 | -0.09 | -0.08 | -0.07 | -0.06 | -0.09 | -0.08 | -0.10 | -0.11 | -0.10 | -0.12 | -0.13 | -0.14 | -0.14 | -0.15 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | -0.86 | -1.14 |
| 2013 | -0.54 | -2.56 | -2.81 |
| 2014 | -0.64 | -1.82 | -2.05 |
| 2015 | -0.46 | -0.81 | -1.00 |
| 2016 | 0.15 | 1.43 | 1.25 |
| 2017 | 0.15 | -1.05 | -1.27 |
| 2018 | 0.23 | -0.29 | -0.51 |
| 2019 | 0.43 | -0.59 | -0.80 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.06 | 0.06 |
