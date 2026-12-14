# dx_redaction_ct_order__w126_z

Minus the number of confidential-treatment orders (CT ORDER) in the last w sessions (the short-interest interaction is left out: short interest starts in 2017-12) [w=126, z].

Family D, catalogue idea FB8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, best half-life | -0.67 |
| **Sharpe, net of 5 bps/side** | **-0.88** |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -2.69% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | -0.11% / -1.98% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.22 | 0.11 | -0.11 | -0.13 | -0.36 | -0.02 | -0.35 | 0.13 | 0.18 | 0.25 | 0.32 | 0.33 | -0.21 | 0.35 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | -0.67 | -2.84% | 0.54% | 4.3% |
| 2 | -0.88 | -0.66 | -2.70% | 0.42% | 3.3% |
| 5 | -0.88 | -0.67 | -2.69% | 0.38% | 3.0% |
| 10 | -0.90 | -0.70 | -2.76% | 0.35% | 2.8% |
| 20 | -0.93 | -0.74 | -2.82% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.10 | -0.09 | -0.09 | -0.09 | -0.08 | -0.07 | -0.06 | -0.09 | -0.08 | -0.10 | -0.10 | -0.10 | -0.12 | -0.13 | -0.13 | -0.14 | -0.15 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | -0.69 | -0.95 |
| 2013 | -0.54 | -2.82 | -3.05 |
| 2014 | -0.64 | -1.92 | -2.15 |
| 2015 | -0.48 | -0.81 | -0.99 |
| 2016 | 0.15 | 1.45 | 1.28 |
| 2017 | 0.13 | -0.82 | -1.02 |
| 2018 | 0.25 | -0.30 | -0.51 |
| 2019 | 0.45 | -0.52 | -0.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.06 | 0.06 |
