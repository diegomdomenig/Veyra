# dx_latent_factor_mom

Factor momentum: sum over the non-neutralised styles of exposure x t-stat of the style's return over L sessions [L=252, rank].

Family D, catalogue idea X1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0055 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.50 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year | -0.08% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.03 | 0.02 | -0.05 | 0.06 | 0.49 | 0.00 | 0.13 | 0.03 | -0.01 | -0.18 | -0.17 | -0.17 | 0.12 | 0.28 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.53 | -1.59% | 2.60% | 20.6% |
| 2 | -0.20 | 0.39 | -0.49% | 1.17% | 9.3% |
| 5 | -0.10 | 0.30 | -0.25% | 0.74% | 5.9% |
| 10 | -0.09 | 0.23 | -0.23% | 0.53% | 4.2% |
| 20 | -0.14 | 0.12 | -0.35% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.55 | 0.44 | 0.43 | 0.45 | 0.44 | 0.45 | 0.43 | 0.43 | 0.39 | 0.37 | 0.36 | 0.34 | 0.37 | 0.39 | 0.39 | 0.44 | 0.45 | 0.42 | 0.38 | 0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.70 | 1.47 | 1.03 |
| 2013 | 0.75 | 2.60 | 2.10 |
| 2014 | 0.43 | -0.53 | -0.99 |
| 2015 | 1.59 | 1.07 | 0.89 |
| 2016 | -0.22 | -0.60 | -0.82 |
| 2017 | 0.13 | -1.53 | -1.88 |
| 2018 | 0.90 | 0.38 | -0.10 |
| 2019 | 0.16 | -0.41 | -0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.49 | 0.70 |
