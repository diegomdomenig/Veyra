# dx_mp_exposure_premium

Monetary-policy exposure: minus the beta of the SIC2-relative return on the TLT return over the last 32 FOMC statement days [n=32, rank].

Family D, catalogue idea R4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.36 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.14** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year | 0.68% / -0.41% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.20 | -0.14 | 0.02 | -0.03 | -0.06 | -0.16 | -0.05 | -0.11 | 0.06 | 0.04 | 0.16 | 0.13 | 0.19 | -0.08 | 0.12 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.10 | -0.40% | 0.31% | 2.5% |
| 2 | -0.23 | 0.12 | -0.34% | 0.27% | 2.1% |
| 5 | -0.21 | 0.13 | -0.32% | 0.26% | 2.0% |
| 10 | -0.18 | 0.15 | -0.27% | 0.24% | 1.9% |
| 20 | -0.14 | 0.18 | -0.21% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.04 | -0.05 | -0.04 | -0.04 | -0.03 | -0.03 | -0.04 | -0.04 | -0.05 | -0.04 | -0.04 | -0.05 | -0.04 | -0.04 | -0.04 | -0.03 | -0.03 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | -0.20 | -0.55 |
| 2013 | 0.65 | 2.04 | 1.70 |
| 2014 | -0.32 | -0.40 | -0.68 |
| 2015 | -0.85 | -2.03 | -2.35 |
| 2016 | 0.27 | 1.23 | 0.91 |
| 2017 | 0.07 | 0.49 | 0.16 |
| 2018 | -0.24 | 0.09 | -0.25 |
| 2019 | 0.09 | 0.50 | 0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.19 | 0.17 |
