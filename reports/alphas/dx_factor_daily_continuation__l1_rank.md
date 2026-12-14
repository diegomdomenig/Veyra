# dx_factor_daily_continuation__l1_rank

Style-factor part of the last L sessions' return (continues) minus the stock-specific part (reverts) [L=1, rank].

Family D, catalogue idea X2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0105 |
| IC information ratio, annualised | 3.04 |
| IC t-stat (Newey-West, 10 lags) | 6.59 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.04 |
| Sharpe, gross, best half-life | 0.92 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.50 |
| annual return, net of 5 bps | -1.47% |
| daily turnover | 28.9% |
| cost-model cost a year | 6.13% |
| long leg / short leg excess return a year | 1.22% / 1.20% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.29 | 0.08 | -0.14 | -0.04 | 0.14 | -0.32 | -0.45 | -0.12 | -0.17 | 0.13 | 0.22 | 0.09 | 0.18 | -0.07 | 0.39 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.84 | 2.04 | -13.26% | 16.97% | 134.7% |
| 2 | -2.71 | 1.89 | -5.99% | 9.92% | 78.7% |
| 5 | -1.36 | 1.64 | -3.18% | 6.75% | 53.6% |
| 10 | -0.77 | 1.35 | -1.89% | 4.94% | 39.2% |
| 20 | -0.56 | 0.92 | -1.47% | 3.64% | 28.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.05 | 0.14 | 0.06 | 0.04 | -0.00 | -0.03 | 0.18 | 0.27 | 0.00 | -0.04 | -0.17 | 0.09 | -0.02 | -0.00 | -0.02 | 0.05 | 0.01 | -0.08 | -0.05 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | 2.80 | 1.19 |
| 2013 | 0.67 | 2.13 | 0.32 |
| 2014 | 1.58 | 0.16 | -1.19 |
| 2015 | 1.62 | -0.38 | -1.77 |
| 2016 | 1.16 | 2.11 | 0.78 |
| 2017 | 0.34 | 0.24 | -1.45 |
| 2018 | 0.77 | -0.50 | -1.84 |
| 2019 | 1.73 | 1.30 | -0.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.78 | 1.06 | 1.38 |
