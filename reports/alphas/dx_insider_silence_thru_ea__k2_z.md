# dx_insider_silence_thru_ea__k2_z

IN3 silence events held through the name's next earnings release and exited k sessions after it (at most 126 sessions) instead of a fixed window (catalogue section 4, interaction 15) [k=2, z].

Family D, catalogue idea IN3x4.15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0058 |
| IC information ratio, annualised | -1.13 |
| IC t-stat (Newey-West, 10 lags) | -3.42 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0013 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, best half-life | 0.78 |
| **Sharpe, net of 5 bps/side** | **0.41** |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 0.75% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 2.39% / -0.98% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.01 | 0.00 | 0.02 | 0.07 | -0.00 | 0.06 | 0.10 | -0.04 | -0.08 | -0.18 | -0.01 | -0.18 | 0.07 | 0.07 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.82 | 0.42% | 1.22% | 9.7% |
| 2 | 0.24 | 0.76 | 0.53% | 0.88% | 7.0% |
| 5 | 0.30 | 0.76 | 0.62% | 0.70% | 5.5% |
| 10 | 0.39 | 0.80 | 0.75% | 0.54% | 4.3% |
| 20 | 0.41 | 0.78 | 0.75% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.58 | -0.61 | -0.56 | -0.57 | -0.58 | -0.65 | -0.61 | -0.63 | -0.64 | -0.64 | -0.62 | -0.59 | -0.57 | -0.54 | -0.48 | -0.43 | -0.46 | -0.43 | -0.46 | -0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.20 | 0.72 | 0.42 |
| 2013 | -0.52 | -0.22 | -0.55 |
| 2014 | -1.08 | 2.55 | 2.12 |
| 2015 | -0.62 | 1.67 | 1.26 |
| 2016 | 0.05 | 0.46 | 0.08 |
| 2017 | -0.04 | 0.76 | 0.35 |
| 2018 | -0.90 | 1.26 | 0.88 |
| 2019 | -1.29 | -0.44 | -0.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.54 | -0.57 | -0.54 |
