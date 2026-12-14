# dx_vwap_twap_accum

Mean of (VWAP - TWAP) / (high - low) to 15:30 over W sessions (volume concentrated at high prices = accumulation) [W=10, rank].

Family D, catalogue idea M11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -1.64 |
| IC t-stat (Newey-West, 10 lags) | -4.36 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, best half-life | -0.49 |
| **Sharpe, net of 5 bps/side** | **-1.42** |
| Sharpe, net, traded one session later | -1.35 |
| Sharpe, net of the cost model ($100M) | -1.60 |
| annual return, net of 5 bps | -1.96% |
| daily turnover | 8.2% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year | -0.64% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | 0.08 | -0.03 | -0.07 | 0.05 | -0.20 | -0.04 | -0.14 | -0.09 | 0.03 | 0.08 | -0.08 | 0.11 | -0.03 | 0.09 | -1.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.55 | -0.50 | -5.72% | 4.84% | 38.4% |
| 2 | -2.43 | -0.31 | -3.12% | 2.47% | 19.6% |
| 5 | -1.89 | -0.31 | -2.46% | 1.80% | 14.3% |
| 10 | -1.63 | -0.41 | -2.18% | 1.38% | 10.9% |
| 20 | -1.42 | -0.49 | -1.96% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.23 | -0.16 | -0.18 | -0.16 | -0.15 | -0.15 | -0.13 | -0.13 | -0.16 | -0.15 | -0.15 | -0.21 | -0.18 | -0.18 | -0.18 | -0.19 | -0.22 | -0.21 | -0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.43 | -0.71 | -1.69 |
| 2013 | -0.16 | 2.00 | 0.95 |
| 2014 | -0.59 | -1.25 | -2.36 |
| 2015 | 0.01 | 0.47 | -0.49 |
| 2016 | -0.21 | -0.94 | -1.75 |
| 2017 | -0.53 | -1.51 | -2.46 |
| 2018 | -0.80 | -1.67 | -2.51 |
| 2019 | -0.19 | 0.00 | -0.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.43 | -0.25 |
