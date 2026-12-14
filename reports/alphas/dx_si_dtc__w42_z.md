# dx_si_dtc__w42_z

Minus days to cover: latest FINRA short interest over the 42-session mean share volume (THIN: short interest from 2018 only) [w=42, z].

Family D, catalogue idea S8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -1.23 |
| IC t-stat (Newey-West, 10 lags) | -1.45 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 1.3% |
| cost-model cost a year | 0.24% |
| long leg / short leg excess return a year | -0.08% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 25% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.09 | 0.10 | -0.07 | 0.06 | 0.00 | -0.06 | 0.08 | 0.11 | 0.05 | 0.06 | 0.11 | 0.07 | -0.12 | 0.09 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | -0.05 | -0.28% | 0.17% | 1.3% |
| 2 | -0.39 | -0.19 | -0.35% | 0.12% | 1.0% |
| 5 | -0.44 | -0.25 | -0.38% | 0.10% | 0.8% |
| 10 | -0.43 | -0.26 | -0.37% | 0.09% | 0.7% |
| 20 | -0.39 | -0.23 | -0.33% | 0.08% | 0.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.37 | -0.39 | -0.39 | -0.39 | -0.42 | -0.41 | -0.43 | -0.44 | -0.40 | -0.36 | -0.36 | -0.34 | -0.36 | -0.37 | -0.37 | -0.37 | -0.39 | -0.39 | -0.38 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | -0.65 | -0.76 | -1.29 |
| 2019 | -0.01 | 0.50 | 0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.69 | 0.01 |
