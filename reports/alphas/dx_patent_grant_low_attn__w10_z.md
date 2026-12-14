# dx_patent_grant_low_attn__w10_z

Unnoticed patent value: KPSS value of grants over the last w sessions / market cap x (1 - rank of Benzinga article count over the same window); 0 without grants [w=10, z].

Family D, catalogue idea PT2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 76% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, best half-life | 1.13 |
| **Sharpe, net of 5 bps/side** | **0.68** |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.54 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year | 2.70% / -0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.03 | 0.01 | -0.04 | 0.10 | 0.08 | 0.07 | 0.07 | -0.13 | -0.05 | -0.16 | -0.00 | -0.22 | 0.08 | 0.08 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 1.04 | -0.43% | 2.35% | 18.6% |
| 2 | 0.43 | 1.24 | 0.90% | 1.44% | 11.4% |
| 5 | 0.63 | 1.22 | 1.32% | 0.98% | 7.8% |
| 10 | 0.68 | 1.13 | 1.41% | 0.67% | 5.3% |
| 20 | 0.63 | 0.97 | 1.29% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.09 | 0.07 | 0.10 | 0.10 | 0.03 | 0.03 | 0.03 | 0.02 | -0.01 | -0.00 | -0.01 | -0.02 | 0.02 | 0.07 | 0.07 | 0.08 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | -0.04 | -0.47 |
| 2013 | -0.48 | -0.04 | -0.48 |
| 2014 | 0.75 | 3.06 | 2.54 |
| 2015 | 0.40 | 2.53 | 2.08 |
| 2016 | 0.65 | 0.44 | 0.09 |
| 2017 | 0.11 | 1.42 | 0.93 |
| 2018 | 0.05 | 0.88 | 0.44 |
| 2019 | -0.69 | 1.41 | 0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.03 | 0.28 |
