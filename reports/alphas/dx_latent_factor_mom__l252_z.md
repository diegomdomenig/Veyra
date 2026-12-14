# dx_latent_factor_mom__l252_z

Factor momentum: sum over the non-neutralised styles of exposure x t-stat of the style's return over L sessions [L=252, z].

Family D, catalogue idea X1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0058 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 3.77 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year | -0.04% / 0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.02 | 0.03 | -0.02 | 0.05 | 0.49 | 0.00 | 0.13 | 0.03 | -0.01 | -0.21 | -0.15 | -0.18 | 0.12 | 0.29 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | 0.51 | -1.44% | 2.66% | 21.1% |
| 2 | -0.14 | 0.36 | -0.39% | 1.19% | 9.5% |
| 5 | -0.07 | 0.27 | -0.21% | 0.75% | 6.0% |
| 10 | -0.07 | 0.20 | -0.22% | 0.54% | 4.3% |
| 20 | -0.13 | 0.10 | -0.37% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.58 | 0.45 | 0.44 | 0.45 | 0.42 | 0.44 | 0.44 | 0.45 | 0.40 | 0.39 | 0.38 | 0.34 | 0.36 | 0.37 | 0.39 | 0.44 | 0.45 | 0.43 | 0.40 | 0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.72 | 1.27 | 0.75 |
| 2013 | 0.77 | 2.50 | 1.95 |
| 2014 | 0.47 | -0.68 | -1.16 |
| 2015 | 1.55 | 0.91 | 0.74 |
| 2016 | -0.11 | -0.47 | -0.68 |
| 2017 | 0.18 | -1.14 | -1.53 |
| 2018 | 0.88 | 0.53 | -0.05 |
| 2019 | 0.16 | -0.05 | -0.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.51 | 0.78 |
