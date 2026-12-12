# rx_fund_pmom12_1_fm_bar

Fundamental + macro-beta kNN (k=10) peers' 12-1 month residual return, neutral to industry and all Barra styles (incl. momentum).

Family B, catalogue idea B*; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.29 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year | 1.04% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.05 | 0.04 | 0.01 | 0.05 | 0.30 | 0.02 | 0.05 | -0.00 | -0.09 | -0.07 | -0.12 | -0.09 | 0.05 | 0.11 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.80 | -0.82% | 1.74% | 13.8% |
| 2 | -0.04 | 0.83 | -0.06% | 1.03% | 8.2% |
| 5 | 0.03 | 0.77 | 0.04% | 0.85% | 6.7% |
| 10 | 0.01 | 0.67 | 0.01% | 0.74% | 5.9% |
| 20 | -0.06 | 0.53 | -0.09% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.32 | 0.36 | 0.36 | 0.36 | 0.37 | 0.34 | 0.33 | 0.33 | 0.33 | 0.31 | 0.34 | 0.36 | 0.37 | 0.34 | 0.36 | 0.37 | 0.36 | 0.35 | 0.34 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.35 | 1.29 | 0.50 |
| 2013 | 0.31 | 1.39 | 0.51 |
| 2014 | 0.17 | 1.20 | 0.28 |
| 2015 | 0.73 | 1.71 | 0.97 |
| 2016 | -0.41 | -1.07 | -1.75 |
| 2017 | 0.24 | -0.21 | -0.98 |
| 2018 | 0.81 | 1.54 | 0.86 |
| 2019 | 0.54 | 0.60 | -0.00 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.48 | 0.48 |
