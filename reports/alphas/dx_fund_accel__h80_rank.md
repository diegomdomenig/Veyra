# dx_fund_accel__h80_rank

Earnings acceleration: [(NI_q - NI_q-4) - (NI_q-1 - NI_q-5)] / market cap when the quarter's net income becomes available, held h sessions [h=80, rank].

Family D, catalogue idea EA5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.62** |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | 0.31% / -0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.02 | 0.00 | -0.01 | -0.02 | 0.12 | 0.02 | 0.00 | 0.02 | -0.07 | -0.07 | -0.06 | -0.02 | 0.01 | 0.03 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.19 | -0.72% | 0.69% | 5.5% |
| 2 | -0.80 | -0.10 | -0.95% | 0.58% | 4.6% |
| 5 | -0.84 | -0.19 | -1.04% | 0.55% | 4.4% |
| 10 | -0.83 | -0.21 | -1.06% | 0.54% | 4.3% |
| 20 | -0.77 | -0.19 | -1.01% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.16 | 0.14 | 0.14 | 0.12 | 0.13 | 0.12 | 0.11 | 0.09 | 0.10 | 0.13 | 0.13 | 0.12 | 0.10 | 0.10 | 0.09 | 0.08 | 0.08 | 0.06 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | -0.96 | -1.75 |
| 2013 | 0.33 | 0.22 | -0.70 |
| 2014 | 0.21 | 0.41 | -0.48 |
| 2015 | 0.64 | 1.03 | 0.29 |
| 2016 | 0.18 | 0.35 | -0.34 |
| 2017 | 0.38 | 1.32 | 0.43 |
| 2018 | -0.05 | -1.22 | -2.10 |
| 2019 | 0.10 | 0.35 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.30 | 0.41 |
