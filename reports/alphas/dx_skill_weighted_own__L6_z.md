# dx_skill_weighted_own__L6_z

Skill-weighted ownership: holdings-weighted mean skill of a stock's active 13F holders (npos 10-500); skill = sum of the last <= 6 realised quarterly SIC2-relative returns of the filer's reported book over (n + 4), at least 4 quarters [L=6, z].

Family D, catalogue idea O7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.47 |
| IC t-stat (Newey-West, 10 lags) | 3.96 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.87 |
| **Sharpe, net of 5 bps/side** | **0.63** |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 1.54% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 1.09% / 0.99% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.05 | 0.01 | 0.00 | 0.08 | 0.58 | 0.03 | 0.35 | 0.02 | -0.23 | -0.32 | -0.20 | -0.27 | 0.12 | 0.45 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.54 | 0.81 | 1.30% | 0.40% | 3.2% |
| 2 | 0.61 | 0.86 | 1.48% | 0.35% | 2.8% |
| 5 | 0.63 | 0.87 | 1.54% | 0.33% | 2.6% |
| 10 | 0.62 | 0.85 | 1.49% | 0.31% | 2.4% |
| 20 | 0.59 | 0.81 | 1.41% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.54 | 0.54 | 0.55 | 0.56 | 0.57 | 0.56 | 0.58 | 0.59 | 0.58 | 0.58 | 0.57 | 0.57 | 0.55 | 0.53 | 0.52 | 0.53 | 0.52 | 0.53 | 0.52 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.62 | 1.29 | 0.98 |
| 2013 | 0.23 | 0.15 | -0.19 |
| 2014 | 0.30 | 1.25 | 0.96 |
| 2015 | 1.02 | 1.84 | 1.63 |
| 2016 | -0.04 | 0.04 | -0.18 |
| 2017 | 0.22 | 0.00 | -0.29 |
| 2018 | 1.08 | 1.36 | 1.18 |
| 2019 | 0.82 | 0.76 | 0.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.65 | 0.48 |
