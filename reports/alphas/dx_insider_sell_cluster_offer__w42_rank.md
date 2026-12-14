# dx_insider_sell_cluster_offer__w42_rank

IN6 (officer/director non-plan sales of >= 20% of the direct holding, minus the count over w sessions, residualised on the 126-session return rank) with events counted twice in firms with an offering or shelf registration in the last 126 sessions (catalogue section 4, interaction 14) [w=42, rank].

Family D, catalogue idea IN6x4.14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, best half-life | 0.61 |
| **Sharpe, net of 5 bps/side** | **0.27** |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | 0.82% / 0.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.22 | 0.10 | 0.03 | 0.08 | -0.02 | 0.77 | 0.09 | 0.19 | 0.14 | -0.23 | -0.23 | -0.25 | -0.21 | 0.13 | 0.68 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.54 | -0.60% | 1.28% | 10.2% |
| 2 | -0.05 | 0.52 | -0.08% | 0.76% | 6.0% |
| 5 | 0.06 | 0.53 | 0.11% | 0.61% | 4.8% |
| 10 | 0.16 | 0.56 | 0.30% | 0.51% | 4.1% |
| 20 | 0.27 | 0.61 | 0.54% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.23 | 0.22 | 0.24 | 0.23 | 0.22 | 0.20 | 0.19 | 0.20 | 0.22 | 0.23 | 0.24 | 0.23 | 0.22 | 0.22 | 0.22 | 0.19 | 0.22 | 0.24 | 0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.05 | 0.28 | -0.13 |
| 2013 | 0.39 | 1.75 | 1.34 |
| 2014 | 0.33 | 1.43 | 1.00 |
| 2015 | 0.63 | 1.02 | 0.74 |
| 2016 | -0.05 | -1.00 | -1.32 |
| 2017 | -0.01 | -0.27 | -0.62 |
| 2018 | 0.44 | 1.56 | 1.24 |
| 2019 | -0.02 | 0.45 | 0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.40 | -0.08 |
