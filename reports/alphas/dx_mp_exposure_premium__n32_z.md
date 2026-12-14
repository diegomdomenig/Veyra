# dx_mp_exposure_premium__n32_z

Monetary-policy exposure: minus the beta of the SIC2-relative return on the TLT return over the last 32 FOMC statement days [n=32, z].

Family D, catalogue idea R4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.19** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.64% / -0.49% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.19 | -0.15 | 0.02 | -0.02 | -0.06 | -0.17 | -0.04 | -0.12 | 0.07 | 0.05 | 0.17 | 0.13 | 0.18 | -0.09 | 0.12 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.00 | -0.60% | 0.34% | 2.7% |
| 2 | -0.29 | 0.01 | -0.53% | 0.29% | 2.3% |
| 5 | -0.27 | 0.02 | -0.49% | 0.27% | 2.2% |
| 10 | -0.24 | 0.04 | -0.44% | 0.26% | 2.1% |
| 20 | -0.19 | 0.08 | -0.35% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.05 | -0.07 | -0.06 | -0.06 | -0.05 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.05 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.00 | -0.94 | -1.23 |
| 2013 | 0.72 | 1.92 | 1.61 |
| 2014 | -0.25 | -0.67 | -0.91 |
| 2015 | -0.85 | -1.67 | -1.93 |
| 2016 | 0.21 | 1.25 | 0.97 |
| 2017 | -0.02 | 0.28 | 0.01 |
| 2018 | -0.30 | 0.43 | 0.14 |
| 2019 | 0.01 | 0.42 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.17 | 0.13 |
