# dx_ea_rev_eps_concord__h20_z

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=20, z].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 5.2% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year | 0.36% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | 0.10 | 0.02 | 0.06 | 0.12 | 0.50 | 0.08 | 0.25 | 0.01 | -0.23 | -0.18 | -0.19 | -0.26 | 0.15 | 0.33 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.54 | -1.63% | 2.50% | 19.8% |
| 2 | -0.54 | 0.47 | -1.05% | 1.73% | 13.7% |
| 5 | -0.47 | 0.41 | -0.83% | 1.31% | 10.4% |
| 10 | -0.26 | 0.47 | -0.42% | 0.94% | 7.5% |
| 20 | 0.04 | 0.60 | 0.06% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.07 | 0.14 | 0.14 | 0.14 | 0.18 | 0.15 | 0.10 | 0.01 | -0.02 | 0.04 | 0.02 | -0.05 | -0.05 | -0.08 | -0.03 | -0.05 | -0.18 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.55 | -1.64 | -2.20 |
| 2013 | -0.01 | 0.84 | 0.09 |
| 2014 | 0.11 | 1.51 | 0.75 |
| 2015 | -0.14 | 2.75 | 2.28 |
| 2016 | 0.53 | -1.48 | -2.03 |
| 2017 | -0.33 | 1.92 | 1.24 |
| 2018 | -0.01 | 1.78 | 1.22 |
| 2019 | 0.43 | -1.00 | -1.47 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.03 | 0.13 |
