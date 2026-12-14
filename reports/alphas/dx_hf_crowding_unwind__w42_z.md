# dx_hf_crowding_unwind__w42_z

Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F holdings over 21-session dollar volume x holders' negative 42-session book-return z, on high-VIX sessions only [w=42, z].

Family D, catalogue idea O12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.22 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.47 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, best half-life | 0.99 |
| **Sharpe, net of 5 bps/side** | **0.52** |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year | 0.69% / 1.53% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | -0.18 | 0.10 | -0.04 | -0.04 | -0.09 | 0.20 | -0.14 | 0.08 | 0.13 | 0.00 | 0.11 | -0.01 | -0.06 | 0.11 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 1.22 | -0.42% | 2.35% | 18.6% |
| 2 | 0.52 | 0.99 | 1.17% | 0.80% | 6.3% |
| 5 | 0.39 | 0.77 | 0.86% | 0.59% | 4.7% |
| 10 | 0.35 | 0.69 | 0.75% | 0.47% | 3.8% |
| 20 | 0.33 | 0.65 | 0.68% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.42 | 0.37 | 0.20 | 0.15 | 0.08 | 0.12 | 0.11 | 0.05 | 0.19 | 0.17 | 0.23 | 0.12 | 0.06 | 0.18 | 0.02 | -0.05 | -0.04 | 0.01 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.60 | 0.19 | -0.19 |
| 2013 | -0.32 | 0.42 | -0.23 |
| 2014 | 1.12 | 1.95 | 1.40 |
| 2015 | 0.36 | 1.41 | 0.85 |
| 2016 | 0.54 | 1.89 | 1.56 |
| 2017 | -0.67 | 0.11 | -0.28 |
| 2018 | 0.48 | 1.40 | 0.81 |
| 2019 | 0.37 | 0.13 | -0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.56 | 0.23 |
