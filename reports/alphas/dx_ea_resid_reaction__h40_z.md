# dx_ea_resid_reaction__h40_z

Residual earnings reaction: 2-session industry-relative return over the release session and the next minus its prediction from EPS and revenue surprise ranks (monthly OLS on past releases), from the close of the second session, linear decay over h sessions [h=40, z].

Family D, catalogue idea EA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 3.70 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, best half-life | 0.84 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.20 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 9.1% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year | 1.03% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.09 | 0.05 | 0.05 | 0.00 | -0.09 | 0.25 | 0.15 | 0.06 | 0.09 | -0.08 | -0.13 | -0.08 | -0.12 | 0.04 | 0.12 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.95 | -0.03% | 1.63% | 13.0% |
| 2 | 0.10 | 0.84 | 0.18% | 1.14% | 9.1% |
| 5 | 0.08 | 0.71 | 0.14% | 0.90% | 7.1% |
| 10 | -0.00 | 0.53 | -0.00% | 0.69% | 5.5% |
| 20 | -0.09 | 0.33 | -0.17% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.40 | 0.36 | 0.37 | 0.33 | 0.25 | 0.30 | 0.30 | 0.29 | 0.34 | 0.31 | 0.24 | 0.26 | 0.26 | 0.23 | 0.15 | 0.18 | 0.18 | 0.19 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | -0.45 | -0.98 |
| 2013 | 0.56 | -0.45 | -1.28 |
| 2014 | 0.48 | 2.28 | 1.38 |
| 2015 | 0.63 | 1.54 | 0.82 |
| 2016 | 0.12 | 0.44 | -0.27 |
| 2017 | 0.22 | 1.62 | 0.78 |
| 2018 | 0.51 | 0.60 | -0.15 |
| 2019 | 0.48 | 1.23 | 0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.55 | 0.39 |
