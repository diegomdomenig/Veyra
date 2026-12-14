# dx_factor_daily_continuation__l4_rank

Style-factor part of the last L sessions' return (continues) minus the stock-specific part (reverts) [L=4, rank].

Family D, catalogue idea X2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 4.05 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, best half-life | 0.59 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 14.8% |
| cost-model cost a year | 2.77% |
| long leg / short leg excess return a year | 0.87% / 0.66% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.30 | 0.07 | -0.14 | -0.05 | 0.14 | -0.39 | -0.38 | -0.13 | -0.18 | 0.15 | 0.24 | 0.13 | 0.20 | -0.08 | 0.41 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.96 | 1.29 | -5.95% | 8.30% | 65.9% |
| 2 | -1.22 | 1.14 | -2.54% | 4.68% | 37.2% |
| 5 | -0.55 | 1.06 | -1.22% | 3.32% | 26.3% |
| 10 | -0.27 | 0.89 | -0.64% | 2.49% | 19.8% |
| 20 | -0.22 | 0.59 | -0.57% | 1.86% | 14.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.14 | 0.05 | 0.11 | 0.26 | 0.32 | 0.26 | 0.03 | -0.06 | -0.07 | -0.09 | -0.03 | -0.06 | -0.03 | -0.01 | 0.04 | -0.08 | -0.08 | -0.10 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.45 | 3.16 | 2.29 |
| 2013 | 0.37 | 1.65 | 0.66 |
| 2014 | 0.69 | -0.57 | -1.31 |
| 2015 | 0.85 | -0.81 | -1.59 |
| 2016 | 0.17 | 2.18 | 1.43 |
| 2017 | 0.57 | 0.21 | -0.72 |
| 2018 | 0.69 | -0.93 | -1.66 |
| 2019 | 0.97 | 0.38 | -0.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.43 | 0.81 |
