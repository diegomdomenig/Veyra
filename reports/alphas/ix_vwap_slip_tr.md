# ix_vwap_slip_tr

Minus log(closing auction / session VWAP of price-eligible trades).

Family J, catalogue idea A8,J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 4.56 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.26 |
| Sharpe, gross, best half-life | 0.51 |
| **Sharpe, net of 5 bps/side** | **-0.90** |
| Sharpe, net, traded one session later | -1.12 |
| Sharpe, net of the cost model ($100M) | -1.71 |
| annual return, net of 5 bps | -2.16% |
| daily turnover | 24.9% |
| cost-model cost a year | 5.09% |
| long leg / short leg excess return a year | 0.52% / 0.73% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.21 | 0.06 | -0.08 | -0.06 | 0.09 | -0.47 | -0.38 | -0.22 | -0.13 | 0.16 | 0.24 | 0.14 | 0.24 | -0.11 | 0.44 | -1.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.91 | 1.26 | -14.51% | 16.91% | 134.2% |
| 2 | -3.14 | 1.47 | -6.74% | 9.65% | 76.6% |
| 5 | -1.77 | 1.30 | -3.79% | 6.34% | 50.3% |
| 10 | -1.18 | 0.93 | -2.63% | 4.46% | 35.4% |
| 20 | -0.90 | 0.51 | -2.16% | 3.13% | 24.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.15 | 0.11 | 0.10 | -0.17 | 0.05 | 0.15 | -0.05 | 0.10 | -0.06 | -0.04 | 0.26 | 0.01 | 0.05 | -0.05 | -0.01 | -0.10 | 0.05 | 0.02 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | 2.10 | 0.55 |
| 2013 | 0.67 | 1.54 | -0.13 |
| 2014 | 1.00 | -1.11 | -2.51 |
| 2015 | 0.77 | 0.62 | -0.57 |
| 2016 | 0.67 | 0.85 | -0.60 |
| 2017 | 0.36 | -0.30 | -1.77 |
| 2018 | 1.02 | -0.68 | -1.96 |
| 2019 | 1.09 | 1.36 | -0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.43 | 1.47 |
