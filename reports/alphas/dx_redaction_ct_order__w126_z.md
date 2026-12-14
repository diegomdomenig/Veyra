# dx_redaction_ct_order__w126_z

Minus the number of confidential-treatment orders (CT ORDER) in the last w sessions (the short-interest interaction is left out: short interest starts in 2017-12) [w=126, z].

Family D, catalogue idea FB8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.77 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.65 |
| Sharpe, gross, best half-life | -0.65 |
| **Sharpe, net of 5 bps/side** | **-0.85** |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -2.67% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.65% |
| long leg / short leg excess return a year | -0.10% / -1.97% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.22 | 0.11 | -0.11 | -0.13 | -0.35 | -0.02 | -0.35 | 0.13 | 0.18 | 0.25 | 0.31 | 0.33 | -0.21 | 0.34 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.65 | -2.84% | 0.55% | 4.4% |
| 2 | -0.86 | -0.64 | -2.69% | 0.42% | 3.3% |
| 5 | -0.85 | -0.65 | -2.67% | 0.38% | 3.0% |
| 10 | -0.88 | -0.68 | -2.73% | 0.35% | 2.8% |
| 20 | -0.91 | -0.72 | -2.81% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.10 | -0.09 | -0.09 | -0.09 | -0.08 | -0.07 | -0.06 | -0.08 | -0.07 | -0.09 | -0.09 | -0.09 | -0.12 | -0.13 | -0.13 | -0.13 | -0.15 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.05 | -0.60 | -0.86 |
| 2013 | -0.55 | -2.93 | -3.16 |
| 2014 | -0.63 | -1.98 | -2.21 |
| 2015 | -0.51 | -0.91 | -1.09 |
| 2016 | 0.16 | 1.56 | 1.39 |
| 2017 | 0.13 | -0.75 | -0.95 |
| 2018 | 0.25 | -0.20 | -0.41 |
| 2019 | 0.43 | -0.52 | -0.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.08 | 0.06 |
