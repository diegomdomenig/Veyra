# dx_activist_13d_drift

First-time activist 13D (board / strategy / sale / buyback / management / engagement intent, no deal), linearly decaying score over 126 sessions from `known` [h=126, rank].

Family D, catalogue idea O13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.74 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0083 / -1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.11 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, best half-life | -0.40 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -2.57% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | -1.33% / -0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.02 | -0.04 | 0.00 | 0.01 | -0.02 | -0.09 | -0.04 | -0.02 | -0.01 | 0.02 | 0.14 | 0.02 | 0.13 | -0.03 | 0.04 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.37 | -2.64% | 0.72% | 5.7% |
| 2 | -0.58 | -0.40 | -2.57% | 0.56% | 4.5% |
| 5 | -0.61 | -0.44 | -2.68% | 0.50% | 4.0% |
| 10 | -0.72 | -0.55 | -3.06% | 0.46% | 3.6% |
| 20 | -0.83 | -0.67 | -3.40% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.18 | 0.20 | 0.21 | 0.20 | 0.21 | 0.18 | 0.18 | 0.20 | 0.23 | 0.26 | 0.26 | 0.28 | 0.28 | 0.28 | 0.28 | 0.32 | 0.37 | 0.37 | 0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.39 | 1.41 | 1.22 |
| 2013 | 0.50 | -1.86 | -2.05 |
| 2014 | 1.02 | -0.72 | -0.92 |
| 2015 | 0.22 | -0.82 | -1.03 |
| 2016 | -0.64 | -0.53 | -0.70 |
| 2017 | 0.05 | -0.23 | -0.43 |
| 2018 | -1.01 | -1.46 | -1.65 |
| 2019 | 0.81 | 0.50 | 0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.02 | 0.23 |
