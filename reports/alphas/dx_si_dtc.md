# dx_si_dtc

Minus days to cover: latest FINRA short interest over the 21-session mean share volume (THIN: short interest from 2018 only) [w=21, rank].

Family D, catalogue idea S8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -1.05 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.28% |
| long leg / short leg excess return a year | 0.10% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 25% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.09 | 0.10 | -0.07 | 0.05 | -0.02 | -0.06 | 0.07 | 0.16 | 0.04 | 0.06 | 0.11 | 0.07 | -0.13 | 0.09 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.17 | -0.16% | 0.23% | 1.8% |
| 2 | -0.27 | 0.01 | -0.21% | 0.15% | 1.2% |
| 5 | -0.37 | -0.12 | -0.28% | 0.12% | 1.0% |
| 10 | -0.42 | -0.21 | -0.32% | 0.10% | 0.8% |
| 20 | -0.42 | -0.23 | -0.32% | 0.08% | 0.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.30 | -0.32 | -0.33 | -0.35 | -0.41 | -0.42 | -0.44 | -0.45 | -0.40 | -0.39 | -0.39 | -0.38 | -0.41 | -0.42 | -0.41 | -0.41 | -0.43 | -0.45 | -0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | nan | n/a | n/a |
| 2014 | nan | n/a | n/a |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | -0.64 | -0.80 | -1.58 |
| 2019 | 0.15 | 1.40 | 0.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.72 | 0.11 |
