# dx_patent_grant_low_attn__w40_z

Unnoticed patent value: KPSS value of grants over the last w sessions / market cap x (1 - rank of Benzinga article count over the same window); 0 without grants [w=40, z].

Family D, catalogue idea PT2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.41 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, best half-life | 0.83 |
| **Sharpe, net of 5 bps/side** | **0.42** |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 4.9% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year | 2.11% / -0.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | 0.03 | -0.02 | -0.03 | 0.09 | 0.09 | 0.05 | 0.10 | -0.14 | -0.06 | -0.17 | -0.02 | -0.24 | 0.08 | 0.10 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.85 | 0.52% | 1.03% | 8.2% |
| 2 | 0.42 | 0.83 | 0.88% | 0.61% | 4.9% |
| 5 | 0.41 | 0.76 | 0.85% | 0.48% | 3.8% |
| 10 | 0.36 | 0.67 | 0.73% | 0.39% | 3.1% |
| 20 | 0.32 | 0.60 | 0.64% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.16 | 0.16 | 0.15 | 0.19 | 0.20 | 0.19 | 0.18 | 0.19 | 0.18 | 0.15 | 0.14 | 0.15 | 0.16 | 0.17 | 0.17 | 0.17 | 0.18 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | -0.26 | -0.68 |
| 2013 | -0.42 | -0.02 | -0.42 |
| 2014 | 0.94 | 2.54 | 2.07 |
| 2015 | 0.28 | 2.18 | 1.80 |
| 2016 | 0.46 | -0.27 | -0.60 |
| 2017 | -0.07 | 0.73 | 0.28 |
| 2018 | 0.39 | 0.84 | 0.42 |
| 2019 | -0.30 | 1.37 | 0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.27 | 0.21 |
