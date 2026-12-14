# dx_guidance_stop__h120_z

Guidance stop: minus 1 for h sessions after an earnings release (8-K EX-99) without a numeric outlook after 4 straight releases with one (regex: outlook/guidance word plus an expectation verb followed by a numeric range) [h=120, z].

Family D, catalogue idea TX10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | -0.0046 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, best half-life | 0.09 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | 0.06% / 0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.06 | 0.00 | -0.02 | -0.05 | 0.07 | 0.01 | 0.08 | 0.00 | 0.02 | -0.02 | -0.03 | -0.12 | -0.00 | 0.03 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.37 | -1.61% | 0.60% | 4.7% |
| 2 | -0.64 | -0.30 | -1.33% | 0.46% | 3.7% |
| 5 | -0.47 | -0.14 | -0.95% | 0.41% | 3.3% |
| 10 | -0.31 | 0.01 | -0.61% | 0.38% | 3.0% |
| 20 | -0.23 | 0.09 | -0.43% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.04 | 0.04 | 0.01 | 0.01 | 0.01 | 0.01 | -0.01 | 0.01 | 0.08 | 0.04 | 0.07 | 0.10 | 0.07 | 0.09 | 0.14 | 0.15 | 0.17 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.47 | 1.00 | 0.70 |
| 2013 | 0.46 | -1.78 | -2.11 |
| 2014 | 0.10 | -0.97 | -1.32 |
| 2015 | 0.33 | 1.33 | 1.02 |
| 2016 | -0.07 | -0.11 | -0.42 |
| 2017 | -0.79 | 0.91 | 0.60 |
| 2018 | 0.42 | -0.34 | -0.64 |
| 2019 | 0.15 | 0.44 | 0.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.14 | -0.16 |
