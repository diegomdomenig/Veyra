# dx_ea_resid_reaction__h80_z

Residual earnings reaction: 2-session industry-relative return over the release session and the next minus its prediction from EPS and revenue surprise ranks (monthly OLS on past releases), from the close of the second session, linear decay over h sessions [h=80, z].

Family D, catalogue idea EA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.70 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year | 0.83% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | 0.10 | 0.05 | 0.01 | -0.10 | 0.36 | 0.15 | 0.03 | 0.14 | -0.10 | -0.16 | -0.06 | -0.14 | 0.04 | 0.21 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.70 | 0.19% | 0.85% | 6.7% |
| 2 | 0.07 | 0.54 | 0.12% | 0.62% | 4.9% |
| 5 | -0.02 | 0.39 | -0.05% | 0.53% | 4.2% |
| 10 | -0.11 | 0.26 | -0.21% | 0.48% | 3.8% |
| 20 | -0.15 | 0.19 | -0.29% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.29 | 0.29 | 0.28 | 0.28 | 0.24 | 0.26 | 0.23 | 0.23 | 0.24 | 0.22 | 0.19 | 0.21 | 0.19 | 0.19 | 0.15 | 0.15 | 0.14 | 0.16 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | -0.70 | -1.20 |
| 2013 | 0.30 | 0.38 | -0.30 |
| 2014 | 0.44 | 1.19 | 0.53 |
| 2015 | 0.69 | 1.14 | 0.51 |
| 2016 | 0.07 | 0.35 | -0.25 |
| 2017 | 0.31 | 1.90 | 1.24 |
| 2018 | 0.31 | 0.95 | 0.38 |
| 2019 | 0.24 | 0.50 | -0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.62 | 0.10 |
