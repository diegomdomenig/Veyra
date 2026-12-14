# dx_latent_factor_mom__l504_rank

Factor momentum: sum over the non-neutralised styles of exposure x t-stat of the style's return over L sessions [L=504, rank].

Family D, catalogue idea X1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.05 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.70% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | -0.26% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.03 | 0.06 | -0.01 | -0.09 | 0.04 | 0.50 | -0.05 | 0.16 | 0.00 | 0.01 | -0.18 | -0.11 | -0.13 | 0.09 | 0.30 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.13 | -2.87% | 2.93% | 23.2% |
| 2 | -0.58 | 0.10 | -1.33% | 1.31% | 10.4% |
| 5 | -0.37 | 0.09 | -0.84% | 0.80% | 6.4% |
| 10 | -0.31 | 0.05 | -0.70% | 0.56% | 4.4% |
| 20 | -0.32 | -0.03 | -0.72% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.32 | 0.30 | 0.32 | 0.30 | 0.32 | 0.32 | 0.32 | 0.25 | 0.26 | 0.23 | 0.19 | 0.22 | 0.24 | 0.23 | 0.27 | 0.27 | 0.23 | 0.16 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.77 | 1.62 | 1.09 |
| 2013 | 0.82 | 0.81 | 0.21 |
| 2014 | 0.53 | -0.38 | -0.83 |
| 2015 | 1.51 | 0.69 | 0.49 |
| 2016 | 0.08 | -0.31 | -0.54 |
| 2017 | -0.25 | -1.81 | -2.15 |
| 2018 | 0.08 | -0.55 | -1.03 |
| 2019 | 0.08 | 0.08 | -0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.54 | 0.43 |
