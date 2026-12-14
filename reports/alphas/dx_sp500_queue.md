# dx_sp500_queue

S&P 500 eligibility queue: universe non-members passing size (>= 10th pct of members' cap) and GAAP-profit (TTM and latest quarter > 0) proxies: size rank among them x exp(-sessions since becoming eligible / 126); 0 otherwise [k=126, rank].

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
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.65 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.35% / -0.58% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.09 | 0.05 | -0.09 | 0.02 | -0.04 | -0.06 | -0.06 | -0.02 | 0.00 | 0.07 | 0.12 | 0.01 | 0.08 | 0.01 | 0.04 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.22 | -1.65% | 0.64% | 5.1% |
| 2 | -0.28 | -0.07 | -1.00% | 0.50% | 3.9% |
| 5 | -0.31 | -0.12 | -1.06% | 0.40% | 3.2% |
| 10 | -0.27 | -0.09 | -0.89% | 0.33% | 2.6% |
| 20 | -0.23 | -0.07 | -0.76% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.62 | -0.61 | -0.65 | -0.63 | -0.64 | -0.65 | -0.62 | -0.59 | -0.57 | -0.59 | -0.59 | -0.60 | -0.60 | -0.66 | -0.64 | -0.63 | -0.63 | -0.62 | -0.57 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | 0.00 | -0.18 |
| 2013 | 0.02 | -0.24 | -0.39 |
| 2014 | -1.44 | -1.65 | -1.85 |
| 2015 | -1.45 | 0.29 | 0.13 |
| 2016 | 0.67 | 1.71 | 1.54 |
| 2017 | -0.60 | -0.82 | -0.98 |
| 2018 | -0.90 | -0.07 | -0.23 |
| 2019 | -0.83 | -0.20 | -0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.85 | -0.57 | -0.32 |
