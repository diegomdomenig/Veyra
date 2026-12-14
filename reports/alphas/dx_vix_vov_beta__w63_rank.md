# dx_vix_vov_beta__w63_rank

Minus the 63-session beta of the market-residual return on daily log changes of VIX and of VVIX (z-scored, averaged) [w=63, rank].

Family D, catalogue idea R8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year | -0.03% / -0.18% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.26 | 0.19 | -0.07 | 0.02 | -0.05 | -0.02 | 0.17 | -0.05 | 0.13 | -0.03 | -0.05 | -0.03 | 0.13 | -0.02 | 0.04 | 0.16 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.06 | -1.71% | 1.60% | 12.7% |
| 2 | -0.42 | 0.03 | -1.00% | 0.83% | 6.6% |
| 5 | -0.39 | -0.02 | -0.93% | 0.62% | 4.9% |
| 10 | -0.38 | -0.07 | -0.92% | 0.52% | 4.1% |
| 20 | -0.35 | -0.07 | -0.85% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.22 | 0.24 | 0.26 | 0.26 | 0.27 | 0.23 | 0.23 | 0.27 | 0.27 | 0.26 | 0.24 | 0.22 | 0.21 | 0.22 | 0.25 | 0.24 | 0.20 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | -0.84 | -1.18 |
| 2013 | 0.24 | 0.78 | 0.43 |
| 2014 | -0.34 | -0.76 | -1.05 |
| 2015 | 0.59 | 0.23 | 0.02 |
| 2016 | 0.67 | -0.76 | -1.04 |
| 2017 | 0.30 | 0.74 | 0.40 |
| 2018 | 0.29 | 0.36 | 0.07 |
| 2019 | 0.19 | -0.15 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.30 | 0.30 |
