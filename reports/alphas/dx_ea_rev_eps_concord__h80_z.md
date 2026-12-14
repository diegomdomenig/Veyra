# dx_ea_rev_eps_concord__h80_z

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=80, z].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 0.25% / 0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | 0.10 | 0.03 | 0.08 | 0.14 | 0.57 | 0.08 | 0.28 | -0.01 | -0.25 | -0.21 | -0.19 | -0.29 | 0.18 | 0.41 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.56 | -0.28% | 0.85% | 6.7% |
| 2 | -0.10 | 0.49 | -0.14% | 0.61% | 4.8% |
| 5 | -0.01 | 0.50 | -0.02% | 0.50% | 4.0% |
| 10 | 0.05 | 0.50 | 0.08% | 0.43% | 3.4% |
| 20 | 0.12 | 0.50 | 0.19% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.41 | 0.40 | 0.43 | 0.43 | 0.43 | 0.45 | 0.44 | 0.44 | 0.46 | 0.48 | 0.47 | 0.46 | 0.44 | 0.40 | 0.40 | 0.41 | 0.40 | 0.37 | 0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.05 | -1.86 | -2.32 |
| 2013 | 0.30 | 0.43 | -0.05 |
| 2014 | 0.33 | 2.19 | 1.71 |
| 2015 | 1.15 | 2.99 | 2.64 |
| 2016 | 0.23 | -2.12 | -2.51 |
| 2017 | 0.64 | 1.40 | 0.99 |
| 2018 | 0.66 | 1.86 | 1.50 |
| 2019 | 0.09 | -1.10 | -1.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.51 | 0.56 |
