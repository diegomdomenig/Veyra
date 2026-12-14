# dx_val_allowance_release__h63_rank

Valuation-allowance release: minus the one-year change in the allowance against deferred tax assets / assets a year earlier, for firms with a TTM loss in the last 3 years, held h sessions after the 10-K [h=63, rank].

Family D, catalogue idea FN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.33** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -2.15 |
| annual return, net of 5 bps | -3.46% |
| daily turnover | 20.0% |
| cost-model cost a year | 22.85% |
| long leg / short leg excess return a year | 2.42% / -2.86% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 6% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.03 | 0.03 | -0.04 | -0.03 | -0.07 | 0.05 | -0.01 | 0.02 | 0.05 | 0.03 | 0.08 | 0.02 | -0.02 | 0.02 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | -0.07 | -3.46% | 2.52% | 20.0% |
| 2 | -0.86 | -0.67 | -3.26% | 0.46% | 3.7% |
| 5 | -0.85 | -0.67 | -3.21% | 0.43% | 3.4% |
| 10 | -0.86 | -0.68 | -3.25% | 0.41% | 3.3% |
| 20 | -0.88 | -0.71 | -3.37% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.46 | -0.68 | -0.59 | -0.55 | -0.57 | -0.58 | -0.43 | -0.66 | -0.63 | -0.71 | -0.54 | -0.60 | -0.70 | -0.66 | -0.70 | -0.57 | -0.47 | -0.30 | -0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | 0.17 | -0.09 |
| 2013 | -0.36 | -1.40 | -1.70 |
| 2014 | -0.16 | -0.43 | -0.75 |
| 2015 | -0.92 | 1.79 | 1.46 |
| 2016 | -1.03 | 0.09 | -0.16 |
| 2017 | -0.24 | -1.78 | -2.01 |
| 2018 | 0.48 | -0.49 | -0.74 |
| 2019 | -0.12 | 0.39 | 0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | -1.26 | -1.75 |
