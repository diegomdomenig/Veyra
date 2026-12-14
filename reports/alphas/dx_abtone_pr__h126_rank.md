# dx_abtone_pr__h126_rank

Abnormal release tone: minus the residual of the EX-99 earnings release's LM tone on ranks of SUE, revenue growth, the 63-session return and a loss dummy; held h sessions [h=126, rank].

Family D, catalogue idea TX5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.41 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-0.52** |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.31% / -0.49% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | -0.10 | 0.01 | -0.03 | -0.01 | -0.23 | -0.05 | -0.24 | 0.07 | 0.07 | 0.26 | 0.20 | 0.35 | -0.07 | 0.21 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.32 | -1.21% | 0.54% | 4.3% |
| 2 | -0.68 | -0.21 | -0.88% | 0.36% | 2.9% |
| 5 | -0.63 | -0.20 | -0.83% | 0.32% | 2.5% |
| 10 | -0.59 | -0.18 | -0.78% | 0.29% | 2.3% |
| 20 | -0.52 | -0.13 | -0.69% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.09 | -0.06 | -0.05 | -0.06 | -0.08 | -0.08 | -0.06 | -0.06 | -0.05 | -0.05 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.32 | 0.76 | 0.35 |
| 2013 | 0.19 | 0.15 | -0.28 |
| 2014 | 0.19 | 0.59 | 0.12 |
| 2015 | -0.50 | -1.27 | -1.59 |
| 2016 | 0.04 | 1.76 | 1.42 |
| 2017 | -0.63 | -1.91 | -2.32 |
| 2018 | -0.32 | -1.77 | -2.20 |
| 2019 | -0.04 | 0.29 | -0.09 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.15 | -0.10 |
