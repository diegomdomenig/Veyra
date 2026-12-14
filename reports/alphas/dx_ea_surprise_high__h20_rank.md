# dx_ea_surprise_high__h20_rank

EA1 consensus EPS surprise at the release with beats scaled by 0.5 + q, q = percentile of nearness to the 52-week high at the prior close (misses unchanged); linear decay over h sessions (catalogue section 4, interaction 8) [h=20, rank].

Family D, catalogue idea EA1x4.8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.07 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, best half-life | 0.43 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 7.7% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year | 0.23% / 0.72% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.02 | 0.01 | 0.08 | 0.01 | 0.16 | 0.04 | 0.06 | 0.01 | -0.09 | -0.05 | -0.05 | -0.05 | 0.04 | 0.04 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | 0.23 | -2.24% | 2.63% | 20.9% |
| 2 | -0.40 | 0.35 | -1.10% | 1.80% | 14.3% |
| 5 | -0.21 | 0.40 | -0.55% | 1.35% | 10.7% |
| 10 | -0.10 | 0.43 | -0.24% | 0.97% | 7.7% |
| 20 | -0.16 | 0.33 | -0.30% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.15 | -0.09 | 0.01 | 0.07 | -0.05 | -0.03 | -0.12 | -0.09 | -0.08 | -0.12 | -0.20 | -0.24 | -0.27 | -0.24 | -0.26 | -0.19 | -0.22 | -0.31 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.83 | 1.19 | 0.95 |
| 2013 | 0.35 | 1.04 | -0.05 |
| 2014 | 0.22 | 0.30 | -0.68 |
| 2015 | 0.07 | 1.48 | 0.74 |
| 2016 | -0.29 | -1.68 | -2.55 |
| 2017 | -0.59 | 0.48 | -0.52 |
| 2018 | -0.10 | 1.21 | 0.35 |
| 2019 | -0.12 | -1.65 | -2.53 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.10 | -0.09 |
