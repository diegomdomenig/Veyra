# dx_ea_resid_reaction__h80_rank

Residual earnings reaction: 2-session industry-relative return over the release session and the next minus its prediction from EPS and revenue surprise ranks (monthly OLS on past releases), from the close of the second session, linear decay over h sessions [h=80, rank].

Family D, catalogue idea EA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | 0.48 |
| **Sharpe, net of 5 bps/side** | **-0.17** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year | 0.56% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | 0.09 | 0.07 | -0.01 | -0.10 | 0.34 | 0.14 | 0.06 | 0.14 | -0.10 | -0.15 | -0.07 | -0.14 | 0.04 | 0.19 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.48 | -0.24% | 0.66% | 5.2% |
| 2 | -0.21 | 0.34 | -0.29% | 0.52% | 4.1% |
| 5 | -0.25 | 0.25 | -0.36% | 0.47% | 3.7% |
| 10 | -0.27 | 0.19 | -0.39% | 0.44% | 3.5% |
| 20 | -0.24 | 0.18 | -0.36% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.28 | 0.28 | 0.28 | 0.25 | 0.26 | 0.24 | 0.22 | 0.23 | 0.22 | 0.20 | 0.22 | 0.21 | 0.18 | 0.16 | 0.15 | 0.14 | 0.16 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | -0.48 | -1.09 |
| 2013 | 0.20 | -0.09 | -0.85 |
| 2014 | 0.49 | 1.53 | 0.83 |
| 2015 | 0.71 | 0.94 | 0.21 |
| 2016 | 0.01 | -0.16 | -0.80 |
| 2017 | 0.25 | 1.32 | 0.64 |
| 2018 | 0.23 | 0.74 | 0.12 |
| 2019 | 0.30 | 0.18 | -0.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.66 | 0.07 |
