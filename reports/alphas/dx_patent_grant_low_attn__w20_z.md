# dx_patent_grant_low_attn__w20_z

Unnoticed patent value: KPSS value of grants over the last w sessions / market cap x (1 - rank of Benzinga article count over the same window); 0 without grants [w=20, z].

Family D, catalogue idea PT2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, best half-life | 1.11 |
| **Sharpe, net of 5 bps/side** | **0.66** |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.51 |
| annual return, net of 5 bps | 1.37% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year | 2.65% / -0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.03 | -0.01 | -0.04 | 0.09 | 0.08 | 0.05 | 0.07 | -0.14 | -0.04 | -0.16 | -0.00 | -0.22 | 0.08 | 0.09 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 1.04 | 0.41% | 1.54% | 12.2% |
| 2 | 0.57 | 1.13 | 1.20% | 0.92% | 7.3% |
| 5 | 0.66 | 1.11 | 1.37% | 0.68% | 5.4% |
| 10 | 0.61 | 0.99 | 1.26% | 0.52% | 4.1% |
| 20 | 0.52 | 0.83 | 1.05% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.13 | 0.14 | 0.14 | 0.18 | 0.19 | 0.17 | 0.18 | 0.22 | 0.15 | 0.13 | 0.13 | 0.13 | 0.13 | 0.15 | 0.17 | 0.15 | 0.14 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.08 | 0.23 | -0.22 |
| 2013 | -0.46 | 0.30 | -0.15 |
| 2014 | 0.93 | 2.77 | 2.26 |
| 2015 | 0.40 | 2.39 | 1.96 |
| 2016 | 0.66 | 0.05 | -0.29 |
| 2017 | -0.02 | 1.53 | 1.03 |
| 2018 | 0.18 | 0.89 | 0.44 |
| 2019 | -0.56 | 1.39 | 0.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.26 | 0.25 |
