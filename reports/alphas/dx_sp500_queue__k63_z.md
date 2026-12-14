# dx_sp500_queue__k63_z

S&P 500 eligibility queue: universe non-members passing size (>= 10th pct of members' cap) and GAAP-profit (TTM and latest quarter > 0) proxies: size rank among them x exp(-sessions since becoming eligible / 63); 0 otherwise [k=63, z].

Family D, catalogue idea F1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -0.84 |
| IC t-stat (Newey-West, 10 lags) | -2.33 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.58 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.56 |
| Sharpe, gross, best half-life | -0.32 |
| **Sharpe, net of 5 bps/side** | **-0.48** |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | -0.47% / -0.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.08 | 0.03 | -0.08 | 0.01 | -0.04 | -0.12 | -0.03 | -0.07 | -0.01 | 0.13 | 0.12 | 0.05 | 0.10 | -0.00 | 0.05 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | -0.56 | -3.42% | 0.84% | 6.7% |
| 2 | -0.78 | -0.58 | -3.16% | 0.58% | 4.6% |
| 5 | -0.67 | -0.49 | -2.64% | 0.46% | 3.6% |
| 10 | -0.56 | -0.39 | -2.12% | 0.39% | 3.1% |
| 20 | -0.48 | -0.32 | -1.75% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.58 | -0.59 | -0.65 | -0.65 | -0.65 | -0.64 | -0.59 | -0.54 | -0.52 | -0.54 | -0.54 | -0.55 | -0.57 | -0.63 | -0.65 | -0.64 | -0.59 | -0.62 | -0.54 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | 0.05 | -0.13 |
| 2013 | -0.03 | -0.43 | -0.59 |
| 2014 | -1.39 | -1.49 | -1.68 |
| 2015 | -1.83 | -0.03 | -0.18 |
| 2016 | 0.47 | 1.60 | 1.43 |
| 2017 | -0.61 | -1.85 | -2.00 |
| 2018 | -0.55 | 0.04 | -0.12 |
| 2019 | -0.43 | -0.70 | -0.84 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.72 | -0.54 | -0.35 |
