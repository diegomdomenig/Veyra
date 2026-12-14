# dx_val_allowance_release

Valuation-allowance release: minus the one-year change in the allowance against deferred tax assets / assets a year earlier, for firms with a TTM loss in the last 3 years, held h sessions after the 10-K [h=126, rank].

Family D, catalogue idea FN5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -1.12 |
| IC t-stat (Newey-West, 10 lags) | -2.62 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.92 |
| Sharpe, gross, best half-life | -0.62 |
| **Sharpe, net of 5 bps/side** | **-0.80** |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -0.94 |
| annual return, net of 5 bps | -2.92% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year | -0.53% / -1.76% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 11% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.11 | 0.11 | -0.10 | -0.13 | -0.19 | -0.00 | -0.09 | 0.06 | 0.10 | 0.14 | 0.23 | 0.16 | -0.11 | 0.12 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | -0.92 | -8.21% | 1.30% | 10.4% |
| 2 | -0.91 | -0.72 | -3.35% | 0.45% | 3.6% |
| 5 | -0.86 | -0.68 | -3.15% | 0.42% | 3.3% |
| 10 | -0.82 | -0.65 | -3.02% | 0.40% | 3.2% |
| 20 | -0.80 | -0.62 | -2.92% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.69 | -0.73 | -0.71 | -0.67 | -0.66 | -0.64 | -0.65 | -0.63 | -0.68 | -0.61 | -0.53 | -0.54 | -0.58 | -0.56 | -0.46 | -0.45 | -0.56 | -0.54 | -0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.08 | -0.45 | -0.60 |
| 2013 | -0.33 | -0.77 | -0.92 |
| 2014 | -0.04 | 0.68 | 0.46 |
| 2015 | -1.39 | -1.26 | -1.45 |
| 2016 | -0.77 | 0.30 | 0.14 |
| 2017 | -1.06 | -2.76 | -2.95 |
| 2018 | -0.64 | -0.58 | -0.79 |
| 2019 | 0.29 | -0.49 | -0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.76 | -0.67 |
