# dx_ea_resid_reaction__h20_rank

Residual earnings reaction: 2-session industry-relative return over the release session and the next minus its prediction from EPS and revenue surprise ranks (monthly OLS on past releases), from the close of the second session, linear decay over h sessions [h=20, rank].

Family D, catalogue idea EA3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, best half-life | 0.27 |
| **Sharpe, net of 5 bps/side** | **-0.41** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 5.0% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | 0.26% / 0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.10 | 0.09 | 0.06 | -0.03 | -0.09 | 0.33 | 0.05 | 0.09 | 0.13 | -0.11 | -0.14 | -0.07 | -0.12 | 0.06 | 0.16 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | 0.05 | -2.83% | 2.67% | 21.2% |
| 2 | -1.08 | 0.12 | -1.81% | 1.77% | 14.1% |
| 5 | -0.76 | 0.26 | -1.14% | 1.28% | 10.2% |
| 10 | -0.56 | 0.30 | -0.73% | 0.88% | 7.0% |
| 20 | -0.41 | 0.27 | -0.52% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.26 | 0.24 | 0.27 | 0.29 | 0.18 | 0.21 | 0.29 | 0.32 | 0.43 | 0.32 | 0.26 | 0.36 | 0.36 | 0.32 | 0.27 | 0.29 | 0.26 | 0.37 | 0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | -0.23 | -0.75 |
| 2013 | 0.07 | -0.49 | -1.36 |
| 2014 | 0.60 | 1.41 | 0.62 |
| 2015 | 0.19 | 0.38 | -0.38 |
| 2016 | -0.13 | -0.76 | -1.46 |
| 2017 | 0.14 | 1.08 | 0.38 |
| 2018 | 0.34 | 0.75 | 0.08 |
| 2019 | 0.87 | 0.17 | -0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.19 | 0.39 |
