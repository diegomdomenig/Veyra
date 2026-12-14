# dx_sp500_queue__k252_z

S&P 500 eligibility queue: universe non-members passing size (>= 10th pct of members' cap) and GAAP-profit (TTM and latest quarter > 0) proxies: size rank among them x exp(-sessions since becoming eligible / 252); 0 otherwise [k=252, z].

Family D, catalogue idea F1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0062 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.45 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.79 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.23% / -0.50% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.09 | 0.05 | -0.10 | 0.02 | -0.04 | -0.08 | -0.05 | -0.04 | 0.00 | 0.10 | 0.12 | 0.02 | 0.09 | 0.00 | 0.04 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.28 | -1.85% | 0.65% | 5.2% |
| 2 | -0.45 | -0.24 | -1.55% | 0.47% | 3.7% |
| 5 | -0.38 | -0.20 | -1.29% | 0.38% | 3.0% |
| 10 | -0.31 | -0.13 | -1.03% | 0.33% | 2.6% |
| 20 | -0.25 | -0.08 | -0.82% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.62 | -0.62 | -0.66 | -0.64 | -0.65 | -0.66 | -0.63 | -0.60 | -0.57 | -0.59 | -0.59 | -0.60 | -0.60 | -0.66 | -0.64 | -0.64 | -0.62 | -0.62 | -0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | 0.05 | -0.12 |
| 2013 | 0.02 | -0.23 | -0.39 |
| 2014 | -1.44 | -1.65 | -1.85 |
| 2015 | -1.60 | 0.12 | -0.04 |
| 2016 | 0.57 | 1.93 | 1.76 |
| 2017 | -0.60 | -0.83 | -1.00 |
| 2018 | -0.81 | -0.04 | -0.22 |
| 2019 | -0.75 | -0.43 | -0.59 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.87 | -0.57 | -0.31 |
