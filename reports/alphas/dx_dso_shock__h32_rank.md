# dx_dso_shock__h32_rank

DSO shock: minus the relative change of days sales outstanding (receivables / quarterly revenue x 91) against the same quarter a year earlier, held h sessions after the filing [h=32, rank].

Family D, catalogue idea FN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | 0.63% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 27% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.01 | -0.01 | 0.08 | -0.04 | 0.06 | 0.02 | -0.06 | 0.03 | -0.02 | -0.09 | 0.03 | -0.03 | 0.10 | 0.03 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.54 | -1.48% | 2.69% | 21.4% |
| 2 | -0.03 | 0.42 | -0.05% | 0.49% | 3.9% |
| 5 | -0.11 | 0.30 | -0.17% | 0.41% | 3.3% |
| 10 | -0.12 | 0.26 | -0.20% | 0.37% | 2.9% |
| 20 | -0.09 | 0.26 | -0.15% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.49 | 0.41 | 0.41 | 0.51 | 0.41 | 0.28 | 0.22 | 0.19 | 0.26 | 0.19 | 0.12 | 0.15 | 0.16 | 0.03 | 0.01 | 0.09 | -0.04 | -0.06 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.03 | 1.78 | 1.33 |
| 2013 | 0.70 | 1.68 | 1.18 |
| 2014 | 0.75 | 1.04 | 0.60 |
| 2015 | 0.39 | -0.81 | -1.25 |
| 2016 | 1.01 | 1.65 | 1.24 |
| 2017 | 0.69 | -0.98 | -1.46 |
| 2018 | 0.33 | -0.68 | -1.18 |
| 2019 | 0.43 | -0.53 | -1.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.27 | 0.59 |
