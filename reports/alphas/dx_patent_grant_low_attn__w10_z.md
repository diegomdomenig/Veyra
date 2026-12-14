# dx_patent_grant_low_attn__w10_z

Unnoticed patent value: KPSS value of grants over the last w sessions / market cap x (1 - rank of Benzinga article count over the same window); 0 without grants [w=10, z].

Family D, catalogue idea PT2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, best half-life | 1.14 |
| **Sharpe, net of 5 bps/side** | **0.69** |
| Sharpe, net, traded one session later | 0.69 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 1.39% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | 2.68% / -0.36% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.03 | 0.01 | -0.04 | 0.10 | 0.07 | 0.07 | 0.07 | -0.13 | -0.04 | -0.15 | 0.00 | -0.22 | 0.08 | 0.08 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 1.03 | -0.48% | 2.31% | 18.4% |
| 2 | 0.42 | 1.25 | 0.85% | 1.42% | 11.3% |
| 5 | 0.64 | 1.24 | 1.29% | 0.97% | 7.7% |
| 10 | 0.69 | 1.14 | 1.39% | 0.67% | 5.3% |
| 20 | 0.64 | 0.99 | 1.29% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.10 | 0.09 | 0.07 | 0.05 | 0.09 | 0.09 | 0.03 | 0.03 | 0.03 | 0.02 | -0.02 | -0.01 | -0.01 | -0.01 | 0.02 | 0.07 | 0.06 | 0.07 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | -0.07 | -0.50 |
| 2013 | -0.49 | 0.03 | -0.41 |
| 2014 | 0.68 | 3.08 | 2.55 |
| 2015 | 0.37 | 2.52 | 2.06 |
| 2016 | 0.64 | 0.48 | 0.11 |
| 2017 | 0.12 | 1.43 | 0.94 |
| 2018 | 0.04 | 0.94 | 0.49 |
| 2019 | -0.68 | 1.39 | 0.86 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.01 | 0.28 |
