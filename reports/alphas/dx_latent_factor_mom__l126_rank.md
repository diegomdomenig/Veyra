# dx_latent_factor_mom__l126_rank

Factor momentum: sum over the non-neutralised styles of exposure x t-stat of the style's return over L sessions [L=126, rank].

Family D, catalogue idea X1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | -0.12% / 0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | 0.01 | 0.06 | -0.02 | 0.03 | 0.40 | 0.04 | 0.09 | 0.02 | -0.00 | -0.13 | -0.17 | -0.11 | 0.08 | 0.20 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.33 | -2.44% | 2.98% | 23.7% |
| 2 | -0.47 | 0.18 | -1.13% | 1.33% | 10.5% |
| 5 | -0.31 | 0.13 | -0.77% | 0.84% | 6.7% |
| 10 | -0.25 | 0.10 | -0.62% | 0.60% | 4.8% |
| 20 | -0.21 | 0.08 | -0.52% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.16 | 0.13 | 0.17 | 0.21 | 0.21 | 0.23 | 0.23 | 0.24 | 0.17 | 0.20 | 0.20 | 0.19 | 0.22 | 0.21 | 0.21 | 0.21 | 0.19 | 0.19 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | 0.67 | 0.24 |
| 2013 | 0.55 | 2.08 | 1.65 |
| 2014 | 0.47 | 0.46 | 0.11 |
| 2015 | 0.49 | 0.39 | 0.19 |
| 2016 | 0.05 | 0.06 | -0.16 |
| 2017 | 0.15 | -1.12 | -1.40 |
| 2018 | 0.26 | -0.07 | -0.52 |
| 2019 | 0.02 | -0.73 | -0.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.16 | 0.43 |
