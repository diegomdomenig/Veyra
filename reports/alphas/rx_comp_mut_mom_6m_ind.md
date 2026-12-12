# rx_comp_mut_mom_6m_ind

Mutual named competitors (10-K): 126-session mean residual return of mutual competitors, industry-neutral only.

Family B, catalogue idea B5; neutralisation: industry; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.53 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.40** |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 1.02% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 2.51% / -0.91% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 21% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.26 | -0.10 | 0.19 | -0.01 | -0.08 | 0.33 | 0.11 | 0.06 | 0.13 | -0.11 | -0.11 | -0.04 | -0.05 | 0.00 | 0.21 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.79 | 0.79% | 1.58% | 12.5% |
| 2 | 0.39 | 0.70 | 0.99% | 0.52% | 4.1% |
| 5 | 0.40 | 0.65 | 1.02% | 0.39% | 3.1% |
| 10 | 0.36 | 0.59 | 0.92% | 0.33% | 2.6% |
| 20 | 0.30 | 0.51 | 0.77% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.63 | 0.67 | 0.68 | 0.68 | 0.66 | 0.64 | 0.67 | 0.67 | 0.63 | 0.64 | 0.65 | 0.64 | 0.65 | 0.60 | 0.59 | 0.60 | 0.56 | 0.59 | 0.62 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.96 | 0.18 | -0.11 |
| 2013 | 0.58 | 1.12 | 0.77 |
| 2014 | 0.69 | 1.63 | 1.33 |
| 2015 | 0.45 | 0.22 | 0.00 |
| 2016 | 0.66 | 0.53 | 0.29 |
| 2017 | 1.23 | -0.03 | -0.25 |
| 2018 | 0.09 | 1.11 | 0.88 |
| 2019 | 0.67 | 0.81 | 0.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.48 | 0.89 |
