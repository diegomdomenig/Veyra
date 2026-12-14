# dx_ea_surprise_opacity__h20_rank

EA1 consensus EPS surprise at the release, scaled by reporting opacity (FB6 percentile o): x (1.5 - o) for beats, x (0.5 + o) for misses; linear decay over h sessions (catalogue section 4, interaction 7) [h=20, rank].

Family D, catalogue idea EA1x4.7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year | 0.19% / 0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.02 | 0.01 | 0.08 | 0.01 | 0.14 | 0.04 | 0.06 | 0.01 | -0.09 | -0.05 | -0.05 | -0.05 | 0.04 | 0.04 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.24 | -2.23% | 2.63% | 20.9% |
| 2 | -0.40 | 0.34 | -1.10% | 1.80% | 14.3% |
| 5 | -0.22 | 0.40 | -0.57% | 1.35% | 10.7% |
| 10 | -0.12 | 0.42 | -0.26% | 0.97% | 7.7% |
| 20 | -0.17 | 0.32 | -0.33% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.16 | -0.10 | -0.00 | 0.05 | -0.07 | -0.05 | -0.13 | -0.10 | -0.10 | -0.13 | -0.21 | -0.24 | -0.28 | -0.25 | -0.27 | -0.20 | -0.23 | -0.31 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.84 | 1.19 | 0.95 |
| 2013 | 0.36 | 0.99 | -0.09 |
| 2014 | 0.22 | 0.32 | -0.65 |
| 2015 | 0.06 | 1.45 | 0.70 |
| 2016 | -0.30 | -1.68 | -2.55 |
| 2017 | -0.61 | 0.42 | -0.58 |
| 2018 | -0.11 | 1.19 | 0.31 |
| 2019 | -0.15 | -1.64 | -2.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.11 | -0.10 |
