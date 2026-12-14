# dx_hf_liquidity_shock__s21_z

Minus the rise of 5-minute price impact (|r| on sqrt dollar volume, to 15:30): mean over S sessions / mean of the 252 before [S=21, z].

Family D, catalogue idea M9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.14 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.35% / 0.78% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.28 | -0.34 | 0.03 | 0.05 | 0.09 | 0.12 | 0.77 | 0.10 | 0.36 | 0.15 | -0.25 | -0.35 | -0.27 | -0.33 | 0.20 | 0.79 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.21 | -0.92% | 1.34% | 10.7% |
| 2 | -0.10 | 0.24 | -0.31% | 0.81% | 6.4% |
| 5 | 0.00 | 0.29 | 0.00% | 0.65% | 5.1% |
| 10 | 0.07 | 0.32 | 0.21% | 0.53% | 4.2% |
| 20 | 0.11 | 0.33 | 0.36% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.52 | 0.53 | 0.54 | 0.55 | 0.56 | 0.58 | 0.61 | 0.62 | 0.63 | 0.63 | 0.63 | 0.64 | 0.64 | 0.64 | 0.66 | 0.66 | 0.67 | 0.67 | 0.66 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.79 | 0.43 | 0.21 |
| 2013 | 0.64 | 0.93 | 0.61 |
| 2014 | 0.76 | 1.08 | 0.80 |
| 2015 | 1.51 | 1.55 | 1.39 |
| 2016 | -0.84 | -1.73 | -1.93 |
| 2017 | 0.27 | 0.10 | -0.15 |
| 2018 | 0.70 | 1.03 | 0.77 |
| 2019 | 0.31 | -0.27 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.64 | 0.51 |
