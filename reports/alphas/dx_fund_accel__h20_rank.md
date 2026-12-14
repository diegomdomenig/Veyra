# dx_fund_accel__h20_rank

Earnings acceleration: [(NI_q - NI_q-4) - (NI_q-1 - NI_q-5)] / market cap when the quarter's net income becomes available, held h sessions [h=20, rank].

Family D, catalogue idea EA5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year | 0.33% / 0.00% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.03 | -0.01 | 0.01 | -0.03 | 0.12 | 0.01 | -0.01 | 0.03 | -0.06 | -0.03 | -0.05 | -0.02 | -0.01 | 0.03 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.40 | -2.44% | 2.89% | 23.0% |
| 2 | -0.95 | 0.40 | -1.49% | 1.88% | 14.9% |
| 5 | -0.63 | 0.58 | -0.83% | 1.34% | 10.6% |
| 10 | -0.58 | 0.49 | -0.63% | 0.92% | 7.3% |
| 20 | -0.57 | 0.32 | -0.60% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.05 | 0.09 | 0.08 | 0.07 | 0.09 | 0.05 | 0.08 | 0.09 | 0.09 | 0.11 | 0.05 | -0.01 | -0.05 | -0.06 | -0.00 | 0.06 | 0.08 | 0.08 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.32 | -0.82 | -1.71 |
| 2013 | 0.69 | -0.31 | -1.40 |
| 2014 | -0.39 | 0.45 | -0.51 |
| 2015 | 0.34 | 1.35 | 0.59 |
| 2016 | 0.27 | 0.24 | -0.53 |
| 2017 | 0.13 | 1.19 | 0.19 |
| 2018 | 0.43 | -0.35 | -1.28 |
| 2019 | 0.11 | 0.58 | -0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.12 | 0.37 |
