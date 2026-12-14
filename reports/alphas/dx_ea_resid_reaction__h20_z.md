# dx_ea_resid_reaction__h20_z

Residual earnings reaction: 2-session industry-relative return over the release session and the next minus its prediction from EPS and revenue surprise ranks (monthly OLS on past releases), from the close of the second session, linear decay over h sessions [h=20, z].

Family D, catalogue idea EA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **-0.15** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year | 0.29% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.09 | 0.05 | 0.00 | -0.10 | 0.38 | 0.08 | 0.09 | 0.11 | -0.12 | -0.16 | -0.09 | -0.14 | 0.07 | 0.20 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.61 | -1.54% | 2.62% | 20.8% |
| 2 | -0.49 | 0.51 | -0.99% | 1.79% | 14.2% |
| 5 | -0.31 | 0.53 | -0.59% | 1.36% | 10.8% |
| 10 | -0.19 | 0.51 | -0.33% | 0.97% | 7.7% |
| 20 | -0.15 | 0.40 | -0.25% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.36 | 0.27 | 0.31 | 0.29 | 0.26 | 0.24 | 0.29 | 0.26 | 0.28 | 0.22 | 0.17 | 0.23 | 0.26 | 0.22 | 0.12 | 0.19 | 0.20 | 0.28 | 0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | -1.21 | -1.64 |
| 2013 | 0.17 | -0.47 | -1.13 |
| 2014 | 0.70 | 1.51 | 0.87 |
| 2015 | 0.06 | 0.78 | 0.22 |
| 2016 | 0.17 | -0.68 | -1.21 |
| 2017 | 0.13 | 1.89 | 1.31 |
| 2018 | 0.40 | 0.86 | 0.34 |
| 2019 | 0.69 | 0.51 | 0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.22 | 0.40 |
