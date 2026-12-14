# dx_skill_weighted_own__L20_z

Skill-weighted ownership: holdings-weighted mean skill of a stock's active 13F holders (npos 10-500); skill = sum of the last <= 20 realised quarterly SIC2-relative returns of the filer's reported book over (n + 4), at least 4 quarters [L=20, z].

Family D, catalogue idea O7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.54 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.79 |
| **Sharpe, net of 5 bps/side** | **0.54** |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.81% / 0.87% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | 0.07 | 0.01 | 0.01 | 0.09 | 0.49 | 0.02 | 0.41 | 0.01 | -0.22 | -0.34 | -0.19 | -0.33 | 0.19 | 0.43 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 0.77 | 1.08% | 0.35% | 2.8% |
| 2 | 0.53 | 0.79 | 1.16% | 0.31% | 2.5% |
| 5 | 0.54 | 0.79 | 1.17% | 0.29% | 2.3% |
| 10 | 0.52 | 0.77 | 1.13% | 0.28% | 2.2% |
| 20 | 0.50 | 0.74 | 1.07% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.44 | 0.43 | 0.44 | 0.45 | 0.45 | 0.44 | 0.44 | 0.45 | 0.44 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 0.32 | 0.00 |
| 2013 | -0.08 | -0.11 | -0.47 |
| 2014 | 0.12 | 1.05 | 0.72 |
| 2015 | 1.00 | 1.71 | 1.48 |
| 2016 | -0.14 | -0.40 | -0.63 |
| 2017 | 0.52 | 1.38 | 1.10 |
| 2018 | 0.95 | 1.17 | 0.95 |
| 2019 | 0.83 | 1.09 | 0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.56 | 0.35 |
