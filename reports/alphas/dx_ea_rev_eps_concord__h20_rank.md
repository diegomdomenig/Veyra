# dx_ea_rev_eps_concord__h20_rank

EPS / revenue surprise concordance at the release: +1 both beat, -1 both miss, -0.25 EPS beat with revenue miss, +0.25 the reverse; linear decay over h sessions [h=20, rank].

Family D, catalogue idea EA2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year | -0.45% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.07 | 0.04 | -0.01 | 0.06 | 0.34 | 0.04 | 0.16 | 0.03 | -0.13 | -0.09 | -0.13 | -0.17 | 0.09 | 0.15 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.13 | -2.58% | 2.72% | 21.6% |
| 2 | -0.83 | -0.15 | -2.51% | 1.81% | 14.4% |
| 5 | -0.71 | -0.16 | -2.04% | 1.33% | 10.5% |
| 10 | -0.53 | -0.09 | -1.41% | 0.92% | 7.3% |
| 20 | -0.35 | 0.03 | -0.82% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.14 | 0.11 | 0.19 | 0.26 | 0.29 | 0.27 | 0.25 | 0.14 | 0.01 | 0.04 | 0.09 | 0.13 | 0.09 | 0.06 | -0.10 | -0.08 | -0.05 | -0.14 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.80 | -1.39 | -1.57 |
| 2013 | -0.33 | 0.43 | -0.34 |
| 2014 | -0.02 | 1.53 | 0.76 |
| 2015 | 0.09 | 2.87 | 2.34 |
| 2016 | 0.60 | -1.64 | -2.23 |
| 2017 | -0.51 | 1.92 | 1.27 |
| 2018 | 0.39 | 1.72 | 1.15 |
| 2019 | 0.53 | -0.85 | -1.29 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.18 | 0.22 |
