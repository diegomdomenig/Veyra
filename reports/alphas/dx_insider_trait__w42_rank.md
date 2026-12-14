# dx_insider_trait__w42_rank

Insider trades (P/S, no plan flag) signed and weighted by the trader's past pre-earnings skill (mean signed 2-session abnormal announcement return after their trades in the 21 sessions before announcements, shrunk by 3); summed over trades known in the last w sessions [w=42, rank].

Family D, catalogue idea IN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | -0.18% / -0.14% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.04 | 0.02 | 0.04 | 0.01 | 0.09 | -0.03 | 0.12 | -0.01 | -0.06 | -0.04 | -0.00 | 0.02 | 0.07 | 0.03 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.04 | -1.47% | 1.17% | 9.3% |
| 2 | -0.93 | -0.20 | -1.39% | 0.84% | 6.7% |
| 5 | -0.94 | -0.31 | -1.40% | 0.69% | 5.5% |
| 10 | -0.87 | -0.32 | -1.30% | 0.57% | 4.5% |
| 20 | -0.69 | -0.21 | -1.02% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.01 | -0.01 | -0.05 | -0.03 | -0.03 | -0.02 | -0.02 | -0.03 | -0.04 | -0.00 | -0.05 | -0.05 | -0.09 | -0.10 | -0.04 | -0.03 | -0.06 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | -1.33 | -1.83 |
| 2013 | -0.07 | -1.23 | -1.80 |
| 2014 | 0.32 | 1.61 | 1.04 |
| 2015 | 0.65 | -0.13 | -0.59 |
| 2016 | -0.09 | -0.20 | -0.64 |
| 2017 | -0.19 | 0.24 | -0.29 |
| 2018 | -0.63 | -0.13 | -0.58 |
| 2019 | 0.03 | -0.42 | -0.83 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.11 | 0.14 |
