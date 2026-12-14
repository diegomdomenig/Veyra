# dx_vwap_twap_accum__w20_z

Mean of (VWAP - TWAP) / (high - low) to 15:30 over W sessions (volume concentrated at high prices = accumulation) [W=20, z].

Family D, catalogue idea M11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -1.43 |
| IC t-stat (Newey-West, 10 lags) | -4.01 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, best half-life | -0.57 |
| **Sharpe, net of 5 bps/side** | **-1.23** |
| Sharpe, net, traded one session later | -1.23 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 5.7% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year | -0.63% / -0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.08 | -0.03 | -0.07 | 0.06 | -0.21 | -0.03 | -0.16 | -0.10 | 0.03 | 0.07 | -0.10 | 0.08 | -0.02 | 0.10 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.19 | -0.47 | -4.42% | 3.53% | 28.0% |
| 2 | -1.75 | -0.38 | -2.44% | 1.66% | 13.2% |
| 5 | -1.50 | -0.46 | -2.10% | 1.20% | 9.5% |
| 10 | -1.38 | -0.55 | -1.97% | 0.93% | 7.4% |
| 20 | -1.23 | -0.57 | -1.79% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.25 | -0.25 | -0.26 | -0.23 | -0.21 | -0.19 | -0.21 | -0.20 | -0.22 | -0.23 | -0.21 | -0.23 | -0.23 | -0.24 | -0.25 | -0.25 | -0.28 | -0.29 | -0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | -0.21 | -0.93 |
| 2013 | -0.11 | 1.08 | 0.31 |
| 2014 | -0.47 | -0.68 | -1.46 |
| 2015 | -0.03 | 0.16 | -0.53 |
| 2016 | -0.27 | -1.11 | -1.70 |
| 2017 | -0.39 | -1.68 | -2.39 |
| 2018 | -0.71 | -1.43 | -2.02 |
| 2019 | -0.16 | -0.35 | -0.94 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.37 | -0.27 |
