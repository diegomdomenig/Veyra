# dx_insider_sell_cluster_offer__w21_z

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with an offering or shelf registration in the last 126 sessions (catalogue section 4, interaction 14) [w=21, z].

Family D, catalogue idea IN6x4.14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.92% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.12 | 0.06 | 0.02 | 0.10 | -0.04 | 0.28 | 0.02 | -0.00 | 0.08 | -0.10 | -0.03 | -0.11 | -0.04 | 0.04 | 0.14 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.68 | -1.23% | 1.85% | 14.7% |
| 2 | -0.77 | 0.37 | -0.98% | 1.20% | 9.5% |
| 5 | -0.66 | 0.28 | -0.84% | 0.95% | 7.5% |
| 10 | -0.44 | 0.37 | -0.54% | 0.74% | 5.9% |
| 20 | -0.10 | 0.56 | -0.12% | 0.55% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.53 | 0.51 | 0.54 | 0.55 | 0.53 | 0.49 | 0.53 | 0.52 | 0.53 | 0.51 | 0.55 | 0.57 | 0.57 | 0.61 | 0.63 | 0.60 | 0.66 | 0.65 | 0.69 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | 1.13 | 0.42 |
| 2013 | 0.74 | 1.65 | 0.85 |
| 2014 | 0.56 | 0.74 | -0.00 |
| 2015 | 1.15 | 0.63 | 0.05 |
| 2016 | -0.47 | -0.35 | -1.00 |
| 2017 | 0.49 | -1.86 | -2.52 |
| 2018 | 0.63 | 1.61 | 0.90 |
| 2019 | 0.60 | 1.16 | 0.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.67 | 0.25 |
