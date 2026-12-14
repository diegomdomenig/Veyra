# dx_hf_liquidity_shock__s10_rank

Minus the rise of 5-minute price impact (|r| on sqrt dollar volume, to 15:30): mean over S sessions / mean of the 252 before [S=10, rank].

Family D, catalogue idea M9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.35 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **0.07** |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | 0.54% / 0.47% |
| beta to the equal-weighted market | -0.05 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.33 | 0.05 | 0.04 | 0.07 | 0.10 | 0.77 | 0.11 | 0.35 | 0.18 | -0.26 | -0.34 | -0.29 | -0.31 | 0.19 | 0.79 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.13 | -2.24% | 2.30% | 18.3% |
| 2 | -0.47 | 0.14 | -1.16% | 1.27% | 10.1% |
| 5 | -0.21 | 0.23 | -0.55% | 0.90% | 7.2% |
| 10 | -0.04 | 0.30 | -0.12% | 0.67% | 5.3% |
| 20 | 0.07 | 0.33 | 0.18% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.38 | 0.39 | 0.42 | 0.44 | 0.47 | 0.50 | 0.51 | 0.52 | 0.53 | 0.53 | 0.52 | 0.55 | 0.55 | 0.54 | 0.56 | 0.56 | 0.58 | 0.60 | 0.60 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.77 | 0.15 | -0.13 |
| 2013 | 0.63 | 1.06 | 0.65 |
| 2014 | 0.58 | 1.03 | 0.65 |
| 2015 | 1.54 | 1.61 | 1.40 |
| 2016 | -1.21 | -1.69 | -1.93 |
| 2017 | 0.20 | 0.13 | -0.17 |
| 2018 | 0.53 | 1.11 | 0.81 |
| 2019 | 0.16 | -0.14 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.54 | 0.46 |
