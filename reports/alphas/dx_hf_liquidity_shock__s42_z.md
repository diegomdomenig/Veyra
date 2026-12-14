# dx_hf_liquidity_shock__s42_z

Minus the rise of 5-minute price impact (|r| on sqrt dollar volume, to 15:30): mean over S sessions / mean of the 252 before [S=42, z].

Family D, catalogue idea M9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 3.83 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **0.14** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 0.40% / 0.75% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.30 | 0.04 | 0.04 | 0.09 | 0.13 | 0.79 | 0.08 | 0.38 | 0.12 | -0.27 | -0.35 | -0.27 | -0.33 | 0.21 | 0.79 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.31 | -0.08% | 0.85% | 6.7% |
| 2 | 0.08 | 0.34 | 0.26% | 0.56% | 4.5% |
| 5 | 0.11 | 0.34 | 0.35% | 0.48% | 3.8% |
| 10 | 0.13 | 0.34 | 0.40% | 0.43% | 3.4% |
| 20 | 0.14 | 0.34 | 0.44% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.65 | 0.64 | 0.65 | 0.66 | 0.66 | 0.67 | 0.69 | 0.68 | 0.68 | 0.67 | 0.68 | 0.68 | 0.68 | 0.68 | 0.69 | 0.70 | 0.69 | 0.69 | 0.68 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.99 | 0.74 | 0.53 |
| 2013 | 0.71 | 1.26 | 0.98 |
| 2014 | 0.67 | 0.99 | 0.71 |
| 2015 | 1.68 | 1.50 | 1.35 |
| 2016 | -0.60 | -1.67 | -1.86 |
| 2017 | 0.48 | 0.12 | -0.12 |
| 2018 | 0.84 | 0.61 | 0.38 |
| 2019 | 0.38 | -0.27 | -0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.66 | 0.65 |
