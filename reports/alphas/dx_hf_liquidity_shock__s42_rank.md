# dx_hf_liquidity_shock__s42_rank

Minus the rise of 5-minute price impact (|r| on sqrt dollar volume, to 15:30): mean over S sessions / mean of the 252 before [S=42, rank].

Family D, catalogue idea M9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 3.54 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **0.11** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.61% / 0.34% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 93% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.27 | 0.07 | 0.02 | 0.06 | 0.13 | 0.79 | 0.07 | 0.37 | 0.12 | -0.28 | -0.33 | -0.28 | -0.31 | 0.20 | 0.78 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.29 | -0.34% | 0.84% | 6.7% |
| 2 | 0.01 | 0.32 | 0.02% | 0.54% | 4.3% |
| 5 | 0.05 | 0.32 | 0.12% | 0.46% | 3.7% |
| 10 | 0.08 | 0.34 | 0.21% | 0.41% | 3.3% |
| 20 | 0.11 | 0.34 | 0.29% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.64 | 0.63 | 0.64 | 0.65 | 0.66 | 0.67 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.68 | 0.69 | 0.69 | 0.70 | 0.71 | 0.71 | 0.71 | 0.70 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.98 | 0.53 | 0.28 |
| 2013 | 0.76 | 1.37 | 1.04 |
| 2014 | 0.55 | 0.90 | 0.54 |
| 2015 | 1.79 | 1.61 | 1.43 |
| 2016 | -0.65 | -1.45 | -1.65 |
| 2017 | 0.48 | 0.28 | 0.01 |
| 2018 | 0.83 | 0.50 | 0.25 |
| 2019 | 0.36 | -0.31 | -0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.70 | 0.69 |
