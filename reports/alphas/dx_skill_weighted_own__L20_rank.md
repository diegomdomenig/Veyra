# dx_skill_weighted_own__L20_rank

Skill-weighted ownership: holdings-weighted mean skill of a stock's active 13F holders (npos 10-500); skill = sum of the last <= 20 realised quarterly SIC2-relative returns of the filer's reported book over (n + 4), at least 4 quarters [L=20, rank].

Family D, catalogue idea O7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 3.80 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, best half-life | 0.83 |
| **Sharpe, net of 5 bps/side** | **0.55** |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 1.05% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.42% |
| long leg / short leg excess return a year | 0.82% / 0.74% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | 0.05 | 0.01 | 0.00 | 0.10 | 0.50 | 0.01 | 0.42 | 0.02 | -0.23 | -0.33 | -0.21 | -0.30 | 0.18 | 0.44 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.51 | 0.81 | 0.98% | 0.32% | 2.6% |
| 2 | 0.55 | 0.83 | 1.05% | 0.29% | 2.3% |
| 5 | 0.54 | 0.81 | 1.03% | 0.28% | 2.2% |
| 10 | 0.50 | 0.77 | 0.96% | 0.26% | 2.1% |
| 20 | 0.46 | 0.72 | 0.87% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.48 | 0.48 | 0.48 | 0.49 | 0.49 | 0.48 | 0.48 | 0.49 | 0.48 | 0.47 | 0.47 | 0.46 | 0.46 | 0.45 | 0.45 | 0.46 | 0.46 | 0.45 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.39 | 0.19 | -0.17 |
| 2013 | 0.11 | 0.03 | -0.38 |
| 2014 | 0.04 | 0.95 | 0.57 |
| 2015 | 0.97 | 1.47 | 1.21 |
| 2016 | -0.18 | -0.23 | -0.48 |
| 2017 | 0.64 | 1.85 | 1.51 |
| 2018 | 1.01 | 1.53 | 1.27 |
| 2019 | 0.84 | 0.90 | 0.69 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.61 | 0.39 |
