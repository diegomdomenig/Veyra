# dx_ea_surprise_opacity__h80_rank

EA1 consensus EPS surprise at the release, scaled by reporting opacity (FB6 percentile o): x (1.5 - o) for beats, x (0.5 + o) for misses; linear decay over h sessions (catalogue section 4, interaction 7) [h=80, rank].

Family D, catalogue idea EA1x4.7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **-0.11** |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year | 0.02% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.00 | 0.04 | 0.09 | 0.03 | 0.15 | 0.07 | 0.02 | 0.03 | -0.10 | -0.04 | -0.03 | -0.05 | 0.03 | 0.06 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.43 | -0.20% | 0.68% | 5.4% |
| 2 | -0.23 | 0.24 | -0.38% | 0.53% | 4.2% |
| 5 | -0.37 | 0.07 | -0.61% | 0.47% | 3.7% |
| 10 | -0.46 | -0.05 | -0.76% | 0.43% | 3.4% |
| 20 | -0.43 | -0.05 | -0.72% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.18 | 0.18 | 0.21 | 0.22 | 0.20 | 0.22 | 0.17 | 0.18 | 0.18 | 0.19 | 0.17 | 0.16 | 0.15 | 0.16 | 0.14 | 0.16 | 0.15 | 0.13 | 0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.35 | 0.64 | 0.28 |
| 2013 | 0.46 | 1.40 | 0.64 |
| 2014 | 0.44 | 1.06 | 0.38 |
| 2015 | 0.99 | 2.79 | 2.17 |
| 2016 | 0.26 | -0.40 | -1.06 |
| 2017 | 0.32 | -0.62 | -1.32 |
| 2018 | 0.15 | 0.38 | -0.30 |
| 2019 | -0.45 | -1.81 | -2.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.34 | 0.28 |
