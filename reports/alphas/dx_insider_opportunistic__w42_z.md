# dx_insider_opportunistic__w42_z

Opportunistic insiders' net open-market purchases (P - S value; owners who traded in each of the 3 previous years but never in one common month) over the last w sessions, over market cap [w=42, z].

Family D, catalogue idea IN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, best half-life | 0.02 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 0.53% / -0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.11 | -0.14 | 0.01 | -0.03 | -0.06 | -0.55 | -0.03 | -0.35 | -0.02 | 0.20 | 0.29 | 0.20 | 0.34 | -0.15 | 0.42 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | -0.01 | -1.31% | 1.05% | 8.3% |
| 2 | -0.47 | -0.04 | -1.04% | 0.71% | 5.6% |
| 5 | -0.44 | -0.07 | -0.98% | 0.58% | 4.6% |
| 10 | -0.39 | -0.05 | -0.85% | 0.49% | 3.9% |
| 20 | -0.28 | 0.02 | -0.61% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.13 | 0.08 | 0.08 | 0.06 | 0.02 | 0.03 | -0.01 | 0.06 | 0.04 | 0.06 | 0.04 | 0.05 | 0.06 | 0.03 | 0.03 | 0.03 | 0.05 | 0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | 0.98 | 0.66 |
| 2013 | 0.40 | -0.24 | -0.62 |
| 2014 | -0.26 | -1.25 | -1.60 |
| 2015 | 0.40 | -2.12 | -2.39 |
| 2016 | -0.45 | 2.33 | 2.04 |
| 2017 | 0.06 | -0.75 | -1.07 |
| 2018 | 0.31 | -0.01 | -0.29 |
| 2019 | 0.61 | 0.85 | 0.61 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.11 | 0.32 |
