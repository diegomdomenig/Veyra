# dx_peer_short_flow

Minus the top-10 business-text peers' mean abnormal directional shorting (21-session mean of the S2 residual z), residual on the stock's own [w=21, rank].

Family D, catalogue idea S12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -2.07 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 6.0% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year | 0.34% / -0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.04 | -0.04 | 0.03 | -0.03 | 0.12 | -0.01 | 0.01 | -0.01 | 0.00 | -0.05 | -0.09 | -0.06 | 0.06 | 0.03 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.95 | -0.32 | -2.80% | 2.09% | 16.6% |
| 2 | -1.24 | -0.18 | -1.78% | 1.27% | 10.1% |
| 5 | -0.96 | -0.07 | -1.39% | 1.03% | 8.2% |
| 10 | -0.76 | 0.01 | -1.11% | 0.88% | 7.0% |
| 20 | -0.59 | 0.08 | -0.88% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.14 | -0.13 | -0.15 | -0.16 | -0.15 | -0.14 | -0.12 | -0.09 | -0.09 | -0.08 | -0.06 | -0.06 | -0.04 | -0.02 | -0.01 | 0.05 | 0.04 | 0.05 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.27 | 0.30 | -0.40 |
| 2013 | -0.34 | -0.68 | -1.51 |
| 2014 | -0.35 | -0.77 | -1.54 |
| 2015 | -0.03 | 1.34 | 0.75 |
| 2016 | -0.35 | 0.13 | -0.48 |
| 2017 | -0.22 | 1.12 | 0.45 |
| 2018 | -0.03 | 0.18 | -0.51 |
| 2019 | -0.33 | -1.17 | -1.75 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.37 | -0.18 |
