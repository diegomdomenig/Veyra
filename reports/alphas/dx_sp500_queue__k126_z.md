# dx_sp500_queue__k126_z

S&P 500 eligibility queue: universe non-members passing size (>= 10th pct of members' cap) and GAAP-profit (TTM and latest quarter > 0) proxies: size rank among them x exp(-sessions since becoming eligible / 126); 0 otherwise [k=126, z].

Family D, catalogue idea F1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0063 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.43 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.05 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, best half-life | -0.16 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | -0.00% / -0.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.09 | 0.05 | -0.09 | 0.02 | -0.04 | -0.10 | -0.05 | -0.06 | -0.00 | 0.11 | 0.12 | 0.03 | 0.09 | -0.01 | 0.05 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.37 | -2.36% | 0.74% | 5.8% |
| 2 | -0.55 | -0.34 | -2.03% | 0.51% | 4.1% |
| 5 | -0.47 | -0.29 | -1.70% | 0.41% | 3.2% |
| 10 | -0.38 | -0.21 | -1.36% | 0.35% | 2.8% |
| 20 | -0.32 | -0.16 | -1.10% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.63 | -0.61 | -0.62 | -0.67 | -0.65 | -0.66 | -0.65 | -0.61 | -0.57 | -0.55 | -0.57 | -0.56 | -0.57 | -0.57 | -0.63 | -0.62 | -0.61 | -0.59 | -0.60 | -0.55 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | 0.05 | -0.12 |
| 2013 | 0.02 | -0.24 | -0.39 |
| 2014 | -1.44 | -1.66 | -1.85 |
| 2015 | -1.81 | -0.05 | -0.19 |
| 2016 | 0.44 | 2.11 | 1.94 |
| 2017 | -0.63 | -1.16 | -1.33 |
| 2018 | -0.69 | -0.13 | -0.29 |
| 2019 | -0.54 | -0.60 | -0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.83 | -0.56 | -0.33 |
