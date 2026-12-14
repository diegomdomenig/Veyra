# dx_hf_crowding_unwind__w42_z

Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F holdings over 21-session dollar volume x holders' negative 42-session book-return z, on high-VIX sessions only [w=42, z].

Family D, catalogue idea O12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 2.45 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, best half-life | 0.96 |
| **Sharpe, net of 5 bps/side** | **0.49** |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year | 0.70% / 1.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | -0.18 | 0.10 | -0.04 | -0.04 | -0.09 | 0.20 | -0.14 | 0.08 | 0.13 | 0.00 | 0.11 | -0.01 | -0.06 | 0.11 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 1.21 | -0.47% | 2.35% | 18.6% |
| 2 | 0.49 | 0.96 | 1.10% | 0.80% | 6.3% |
| 5 | 0.37 | 0.76 | 0.81% | 0.59% | 4.7% |
| 10 | 0.34 | 0.68 | 0.71% | 0.47% | 3.8% |
| 20 | 0.32 | 0.64 | 0.65% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.41 | 0.38 | 0.20 | 0.16 | 0.08 | 0.12 | 0.11 | 0.05 | 0.18 | 0.16 | 0.23 | 0.12 | 0.06 | 0.17 | 0.01 | -0.05 | -0.05 | 0.01 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.64 | 0.20 | -0.19 |
| 2013 | -0.34 | 0.39 | -0.28 |
| 2014 | 1.13 | 1.97 | 1.43 |
| 2015 | 0.39 | 1.34 | 0.79 |
| 2016 | 0.56 | 1.85 | 1.52 |
| 2017 | -0.59 | 0.09 | -0.30 |
| 2018 | 0.46 | 1.37 | 0.77 |
| 2019 | 0.40 | 0.09 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.57 | 0.22 |
