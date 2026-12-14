# dx_patent_grant_low_attn__w20_z

Unnoticed patent value: KPSS value of grants over the last w sessions / market cap x (1 - rank of Benzinga article count over the same window); 0 without grants [w=20, z].

Family D, catalogue idea PT2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 71% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.15 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, best half-life | 1.11 |
| **Sharpe, net of 5 bps/side** | **0.66** |
| Sharpe, net, traded one session later | 0.69 |
| Sharpe, net of the cost model ($100M) | 0.52 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year | 2.71% / -0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.04 | -0.01 | -0.04 | 0.10 | 0.09 | 0.05 | 0.07 | -0.15 | -0.04 | -0.16 | -0.01 | -0.22 | 0.08 | 0.09 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 1.04 | 0.44% | 1.56% | 12.4% |
| 2 | 0.58 | 1.13 | 1.23% | 0.93% | 7.4% |
| 5 | 0.66 | 1.11 | 1.41% | 0.69% | 5.5% |
| 10 | 0.61 | 0.98 | 1.28% | 0.52% | 4.1% |
| 20 | 0.51 | 0.82 | 1.05% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.14 | 0.13 | 0.14 | 0.14 | 0.18 | 0.19 | 0.16 | 0.18 | 0.21 | 0.14 | 0.13 | 0.13 | 0.13 | 0.12 | 0.15 | 0.17 | 0.15 | 0.14 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | 0.26 | -0.18 |
| 2013 | -0.46 | 0.23 | -0.22 |
| 2014 | 0.95 | 2.80 | 2.29 |
| 2015 | 0.43 | 2.41 | 1.98 |
| 2016 | 0.66 | 0.05 | -0.29 |
| 2017 | -0.02 | 1.53 | 1.04 |
| 2018 | 0.19 | 0.85 | 0.40 |
| 2019 | -0.58 | 1.42 | 0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.26 | 0.25 |
