# dx_onvar_gated_rev__w252_rank

Conditioner K5: minus today's industry-relative return x (1 - rank of the overnight variance share over W sessions) [W=252, rank].

Family D, catalogue idea K5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 1.97 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, best half-life | 0.88 |
| **Sharpe, net of 5 bps/side** | **-0.42** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.29% |
| daily turnover | 29.9% |
| cost-model cost a year | 6.15% |
| long leg / short leg excess return a year | 1.47% / 1.25% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.32 | 0.05 | -0.13 | -0.05 | 0.12 | -0.48 | -0.50 | -0.18 | -0.13 | 0.16 | 0.27 | 0.15 | 0.24 | -0.11 | 0.57 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.51 | 0.83 | -14.57% | 16.18% | 128.4% |
| 2 | -2.72 | 1.35 | -7.01% | 10.24% | 81.2% |
| 5 | -1.33 | 1.39 | -3.57% | 7.07% | 56.1% |
| 10 | -0.68 | 1.24 | -1.92% | 5.18% | 41.1% |
| 20 | -0.42 | 0.88 | -1.29% | 3.77% | 29.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.12 | 0.11 | 0.17 | -0.10 | 0.02 | 0.16 | 0.13 | 0.03 | -0.11 | 0.01 | 0.14 | 0.08 | 0.04 | -0.20 | -0.14 | 0.12 | 0.17 | -0.11 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.46 | 2.20 | 0.73 |
| 2013 | 0.54 | 1.64 | -0.21 |
| 2014 | 1.06 | -0.70 | -1.88 |
| 2015 | 1.14 | -0.42 | -1.43 |
| 2016 | 0.74 | 2.05 | 0.81 |
| 2017 | 0.66 | 0.86 | -0.58 |
| 2018 | 0.80 | 0.13 | -1.14 |
| 2019 | 0.80 | 2.04 | 0.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.93 | 1.12 |
