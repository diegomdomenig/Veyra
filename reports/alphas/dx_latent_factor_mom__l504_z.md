# dx_latent_factor_mom__l504_z

Factor momentum: sum over the non-neutralised styles of exposure x t-stat of the style's return over L sessions [L=504, z].

Family D, catalogue idea X1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.43 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.32** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.88% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | -0.40% / 0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | 0.03 | 0.01 | -0.09 | 0.03 | 0.52 | -0.04 | 0.18 | -0.00 | 0.00 | -0.22 | -0.08 | -0.15 | 0.11 | 0.33 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.07 | -3.09% | 3.03% | 24.0% |
| 2 | -0.57 | 0.02 | -1.55% | 1.35% | 10.7% |
| 5 | -0.38 | 0.01 | -1.03% | 0.82% | 6.5% |
| 10 | -0.32 | -0.02 | -0.88% | 0.56% | 4.5% |
| 20 | -0.35 | -0.10 | -0.94% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.32 | 0.30 | 0.32 | 0.28 | 0.31 | 0.30 | 0.31 | 0.24 | 0.24 | 0.22 | 0.20 | 0.21 | 0.23 | 0.22 | 0.25 | 0.26 | 0.22 | 0.16 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.77 | 1.36 | 0.90 |
| 2013 | 0.76 | 0.95 | 0.42 |
| 2014 | 0.54 | -0.71 | -1.11 |
| 2015 | 1.38 | 0.51 | 0.34 |
| 2016 | 0.24 | -0.46 | -0.65 |
| 2017 | -0.27 | -1.91 | -2.23 |
| 2018 | 0.25 | -0.45 | -0.88 |
| 2019 | 0.02 | 0.17 | -0.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.51 | 0.52 |
