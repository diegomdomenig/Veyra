# dx_analyst_down_drift

Minus the number of brokers downgrading (Benzinga analyst headlines, 15:30 rule) when the previous session's residual was within 2 sigma and no earnings release was known that session or the one before; linear decay over h sessions [h=10, rank].

Family D, catalogue idea AN1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.57 |
| IC t-stat (Newey-West, 10 lags) | -1.76 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, best half-life | 0.46 |
| **Sharpe, net of 5 bps/side** | **-0.59** |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -1.27% |
| daily turnover | 16.0% |
| cost-model cost a year | 3.17% |
| long leg / short leg excess return a year | -0.11% / 1.10% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.06 | 0.09 | -0.03 | 0.06 | 0.01 | 0.24 | -0.02 | 0.14 | -0.16 | -0.08 | -0.12 | -0.10 | -0.10 | 0.09 | 0.11 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.83 | -1.41% | 3.08% | 24.4% |
| 2 | -0.59 | 0.46 | -1.27% | 2.02% | 16.0% |
| 5 | -0.67 | 0.21 | -1.32% | 1.49% | 11.8% |
| 10 | -0.76 | -0.02 | -1.35% | 1.07% | 8.5% |
| 20 | -0.76 | -0.16 | -1.26% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.22 | -0.25 | -0.27 | -0.31 | -0.24 | -0.22 | -0.22 | -0.27 | -0.23 | -0.24 | -0.27 | -0.31 | -0.21 | -0.21 | -0.31 | -0.38 | -0.34 | -0.45 | -0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.42 | 0.56 | -0.54 |
| 2013 | 0.42 | 1.85 | 0.61 |
| 2014 | -0.40 | 0.80 | -0.32 |
| 2015 | -0.94 | 0.79 | -0.04 |
| 2016 | -0.75 | -0.75 | -1.82 |
| 2017 | 0.20 | 0.25 | -0.85 |
| 2018 | -0.28 | -0.38 | -1.47 |
| 2019 | -0.01 | 0.70 | -0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.43 | -0.35 |
