# dx_activist_13d_drift__h63_rank

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 63 sessions from `known` [h=63, rank].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year | -0.77% / 0.37% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.06 | 0.00 | 0.03 | -0.01 | -0.09 | 0.01 | -0.02 | 0.04 | 0.02 | 0.10 | 0.02 | 0.11 | -0.04 | 0.03 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.20 | -2.56% | 1.06% | 8.4% |
| 2 | -0.26 | -0.09 | -1.55% | 0.79% | 6.3% |
| 5 | -0.23 | -0.07 | -1.32% | 0.67% | 5.3% |
| 10 | -0.30 | -0.14 | -1.60% | 0.59% | 4.7% |
| 20 | -0.44 | -0.29 | -2.16% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.30 | 0.25 | 0.28 | 0.29 | 0.25 | 0.23 | 0.17 | 0.19 | 0.20 | 0.24 | 0.31 | 0.30 | 0.33 | 0.37 | 0.45 | 0.44 | 0.46 | 0.46 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.71 | 2.16 | 1.99 |
| 2013 | 0.58 | -2.21 | -2.37 |
| 2014 | 1.33 | -0.35 | -0.51 |
| 2015 | 0.14 | -0.54 | -0.77 |
| 2016 | -0.32 | 0.37 | 0.22 |
| 2017 | 0.49 | -1.09 | -1.27 |
| 2018 | -1.00 | -0.51 | -0.69 |
| 2019 | 0.63 | 0.83 | 0.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.32 | 0.22 |
