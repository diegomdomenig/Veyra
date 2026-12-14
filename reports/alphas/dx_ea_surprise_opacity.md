# dx_ea_surprise_opacity

EA1 consensus EPS surprise at the release, scaled by reporting opacity (FB6 percentile o): x (1.5 - o) for beats, x (0.5 + o) for misses; linear decay over h sessions (catalogue section 4, interaction 7) [h=40, rank].

Family D, catalogue idea EA1x4.7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 9.3% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year | 0.59% / 0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.02 | 0.01 | 0.07 | 0.00 | 0.11 | 0.03 | 0.03 | 0.02 | -0.07 | -0.04 | -0.04 | -0.04 | 0.02 | 0.03 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.62 | -0.36% | 1.66% | 13.2% |
| 2 | -0.14 | 0.48 | -0.31% | 1.17% | 9.3% |
| 5 | -0.17 | 0.39 | -0.35% | 0.92% | 7.3% |
| 10 | -0.29 | 0.23 | -0.53% | 0.70% | 5.6% |
| 20 | -0.37 | 0.07 | -0.65% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.21 | -0.19 | -0.14 | -0.11 | -0.14 | -0.10 | -0.13 | -0.12 | -0.04 | 0.04 | 0.03 | 0.04 | 0.04 | 0.07 | 0.05 | 0.09 | 0.14 | 0.05 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.24 | 1.09 | 0.83 |
| 2013 | 0.42 | 1.93 | 0.60 |
| 2014 | 0.23 | 0.20 | -0.97 |
| 2015 | 0.53 | 1.62 | 0.69 |
| 2016 | -0.30 | -1.30 | -2.31 |
| 2017 | -0.22 | 0.46 | -0.73 |
| 2018 | -0.28 | 1.07 | 0.00 |
| 2019 | -0.47 | -1.36 | -2.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.17 | 0.02 |
