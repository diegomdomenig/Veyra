# dx_ea_rev_eps_concord__h80_rank

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=80, rank].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.35 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | -0.58% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.08 | 0.03 | 0.01 | 0.10 | 0.45 | 0.05 | 0.23 | -0.01 | -0.19 | -0.14 | -0.16 | -0.25 | 0.14 | 0.26 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.50 | -0.05 | -1.12% | 0.75% | 6.0% |
| 2 | -0.47 | -0.08 | -1.01% | 0.57% | 4.6% |
| 5 | -0.43 | -0.08 | -0.91% | 0.49% | 3.9% |
| 10 | -0.41 | -0.08 | -0.86% | 0.44% | 3.5% |
| 20 | -0.38 | -0.07 | -0.79% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.46 | 0.41 | 0.41 | 0.43 | 0.46 | 0.48 | 0.46 | 0.46 | 0.45 | 0.43 | 0.43 | 0.46 | 0.42 | 0.38 | 0.37 | 0.37 | 0.34 | 0.31 | 0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | -2.39 | -2.58 |
| 2013 | 0.32 | 0.43 | -0.04 |
| 2014 | 0.39 | 2.04 | 1.56 |
| 2015 | 1.24 | 3.05 | 2.70 |
| 2016 | 0.20 | -2.37 | -2.76 |
| 2017 | 0.73 | 1.43 | 1.03 |
| 2018 | 0.74 | 1.83 | 1.47 |
| 2019 | 0.23 | -0.98 | -1.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.57 | 0.68 |
