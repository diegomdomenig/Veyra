# dx_mp_exposure_premium__n16_z

Monetary-policy exposure: minus the beta of the SIC2-relative return on the TLT return over the last 16 FOMC statement days [n=16, z].

Family D, catalogue idea R4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 0.67% / -0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.15 | -0.12 | 0.02 | -0.02 | -0.00 | -0.01 | -0.02 | -0.08 | 0.05 | -0.05 | 0.08 | -0.02 | 0.07 | -0.05 | 0.07 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.15 | -0.32% | 0.38% | 3.0% |
| 2 | -0.13 | 0.15 | -0.27% | 0.33% | 2.6% |
| 5 | -0.16 | 0.12 | -0.32% | 0.31% | 2.4% |
| 10 | -0.17 | 0.10 | -0.35% | 0.29% | 2.3% |
| 20 | -0.17 | 0.09 | -0.34% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.10 | 0.10 | 0.08 | 0.09 | 0.07 | 0.07 | 0.05 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.03 | -0.41 | -0.69 |
| 2013 | 0.47 | -0.16 | -0.46 |
| 2014 | -0.35 | 0.49 | 0.17 |
| 2015 | -0.24 | -0.30 | -0.57 |
| 2016 | 0.04 | 0.32 | 0.07 |
| 2017 | 0.40 | 1.32 | 1.02 |
| 2018 | -0.06 | -0.24 | -0.52 |
| 2019 | 0.35 | 0.34 | 0.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.00 | 0.28 |
