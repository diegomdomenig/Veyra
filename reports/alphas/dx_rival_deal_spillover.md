# dx_rival_deal_spillover

Rival deal spillover: weighted count of top-10 business-text peers that became takeover targets (tender offer, merger proxy, going private) in the last 63 sessions [h=63, rank].

Family D, catalogue idea L10; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.50** |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | -0.33% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.03 | 0.02 | -0.02 | 0.07 | 0.06 | -0.06 | 0.02 | -0.02 | -0.02 | -0.07 | 0.01 | -0.02 | 0.08 | 0.02 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.06 | -1.41% | 1.03% | 8.2% |
| 2 | -0.61 | -0.15 | -1.34% | 0.77% | 6.1% |
| 5 | -0.60 | -0.20 | -1.30% | 0.63% | 5.0% |
| 10 | -0.59 | -0.21 | -1.23% | 0.53% | 4.2% |
| 20 | -0.50 | -0.14 | -0.96% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.01 | -0.03 | -0.04 | -0.06 | -0.06 | -0.06 | -0.04 | 0.04 | -0.01 | 0.01 | -0.04 | -0.01 | -0.04 | -0.02 | -0.03 | -0.03 | -0.02 | -0.03 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | 0.51 | 0.16 |
| 2013 | 0.43 | -0.55 | -0.94 |
| 2014 | -0.25 | -1.51 | -1.86 |
| 2015 | -0.44 | 1.06 | 0.70 |
| 2016 | 0.36 | -1.94 | -2.25 |
| 2017 | 0.87 | 0.82 | 0.43 |
| 2018 | -0.54 | -0.72 | -1.12 |
| 2019 | -0.56 | 1.60 | 1.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.05 | 0.19 |
