# dx_rival_deal_spillover__h32_z

Rival deal spillover: weighted count of top-10 business-text peers that became takeover targets (tender offer, merger proxy, going private) in the last 32 sessions [h=32, z].

Family D, catalogue idea L10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.10 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0029 / 0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.39 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.46** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -1.32% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year | -0.24% / 0.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.03 | 0.04 | -0.01 | 0.02 | 0.06 | 0.02 | -0.00 | -0.01 | -0.04 | -0.03 | -0.03 | -0.02 | 0.09 | 0.02 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.14 | -1.50% | 1.67% | 13.3% |
| 2 | -0.46 | 0.04 | -1.32% | 1.17% | 9.3% |
| 5 | -0.49 | -0.06 | -1.33% | 0.92% | 7.3% |
| 10 | -0.51 | -0.13 | -1.32% | 0.73% | 5.8% |
| 20 | -0.46 | -0.11 | -1.06% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.00 | -0.02 | -0.03 | 0.06 | 0.08 | 0.08 | 0.14 | 0.23 | 0.15 | 0.25 | 0.26 | 0.24 | 0.09 | 0.02 | -0.05 | -0.01 | 0.05 | 0.20 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.90 | -0.15 | -0.62 |
| 2013 | 0.12 | -1.81 | -2.34 |
| 2014 | -0.17 | 1.32 | 0.74 |
| 2015 | 0.07 | 0.68 | 0.19 |
| 2016 | -0.24 | -0.28 | -0.74 |
| 2017 | 0.25 | 1.19 | 0.62 |
| 2018 | -0.99 | 0.19 | -0.28 |
| 2019 | -0.35 | -0.61 | -1.04 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.22 | 0.15 |
