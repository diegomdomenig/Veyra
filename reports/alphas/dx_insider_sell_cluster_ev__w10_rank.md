# dx_insider_sell_cluster_ev__w10_rank

IN6 with the 126-session-return part removed on the names with sales only (others 0): minus the number of officer/director non-plan sales of at least 20% of the direct holding over the last w sessions [w=10, rank].

Family D, catalogue idea IN6b; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.16 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.62 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 5.8% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | 0.68% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.02 | 0.05 | -0.05 | 0.08 | 0.07 | -0.05 | -0.03 | -0.08 | -0.00 | 0.02 | 0.11 | -0.02 | 0.07 | 0.00 | 0.05 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 0.56 | -3.00% | 3.69% | 29.2% |
| 2 | -1.06 | 0.51 | -1.67% | 2.22% | 17.6% |
| 5 | -0.91 | 0.39 | -1.24% | 1.53% | 12.1% |
| 10 | -0.63 | 0.46 | -0.76% | 1.06% | 8.4% |
| 20 | -0.25 | 0.62 | -0.28% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.55 | 0.50 | 0.56 | 0.51 | 0.48 | 0.56 | 0.37 | 0.31 | 0.38 | 0.33 | 0.40 | 0.40 | 0.47 | 0.56 | 0.62 | 0.49 | 0.52 | 0.64 | 0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.21 | 1.06 | 0.04 |
| 2013 | 1.36 | 1.70 | 0.71 |
| 2014 | 0.69 | 0.62 | -0.26 |
| 2015 | 1.15 | 0.19 | -0.63 |
| 2016 | -0.38 | 0.71 | -0.13 |
| 2017 | 0.14 | -1.94 | -2.96 |
| 2018 | 0.60 | 1.43 | 0.64 |
| 2019 | 0.93 | 0.90 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.91 | 0.58 |
