# rx_fund_valgap_np_in

Valuation gap vs same-SIC peers matched on non-price fundamentals (k=10): minus the mean rank of own-minus-peer log EV/sales, mcap/assets, mcap/book, EV/gross profit.

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0039 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -1.96 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.17 |
| **Sharpe, net of 5 bps/side** | **-0.37** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.04% / -0.56% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.13 | -0.18 | 0.00 | -0.04 | -0.12 | -0.70 | -0.05 | -0.48 | -0.02 | 0.31 | 0.46 | 0.41 | 0.40 | -0.20 | 0.80 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.13 | -1.12% | 0.50% | 4.0% |
| 2 | -0.37 | -0.17 | -1.07% | 0.32% | 2.6% |
| 5 | -0.39 | -0.21 | -1.14% | 0.28% | 2.2% |
| 10 | -0.41 | -0.23 | -1.19% | 0.26% | 2.1% |
| 20 | -0.42 | -0.25 | -1.21% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.39 | -0.43 | -0.44 | -0.45 | -0.45 | -0.45 | -0.46 | -0.46 | -0.46 | -0.47 | -0.48 | -0.49 | -0.51 | -0.51 | -0.51 | -0.50 | -0.49 | -0.49 | -0.50 | -0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.36 | 0.50 | 0.27 |
| 2013 | 0.59 | 1.61 | 1.34 |
| 2014 | 0.01 | -0.23 | -0.49 |
| 2015 | -1.12 | -1.14 | -1.33 |
| 2016 | 0.85 | 1.83 | 1.64 |
| 2017 | -0.80 | -1.21 | -1.44 |
| 2018 | -1.22 | -1.47 | -1.66 |
| 2019 | -1.11 | -0.62 | -0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.69 | -0.12 |
