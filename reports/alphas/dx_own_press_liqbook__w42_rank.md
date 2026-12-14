# dx_own_press_liqbook__w42_rank

Holder pressure, each holder weighted by the stock's book weight x its liquidity percentile in the book: 42-session book return; orthogonalised [w=42, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 2.84 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.37 |
| Sharpe, gross, best half-life | 0.99 |
| **Sharpe, net of 5 bps/side** | **0.30** |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | 1.02% / 0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.03 | 0.02 | 0.03 | -0.03 | -0.02 | 0.12 | -0.01 | -0.01 | 0.03 | -0.01 | -0.03 | -0.04 | 0.01 | 0.02 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 1.37 | -0.90% | 2.93% | 23.3% |
| 2 | 0.22 | 1.16 | 0.36% | 1.30% | 10.3% |
| 5 | 0.30 | 0.99 | 0.50% | 0.90% | 7.2% |
| 10 | 0.29 | 0.86 | 0.49% | 0.71% | 5.7% |
| 20 | 0.29 | 0.78 | 0.49% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.26 | 0.19 | 0.17 | 0.15 | 0.09 | 0.07 | 0.10 | 0.14 | 0.10 | 0.07 | 0.07 | 0.07 | 0.12 | 0.10 | 0.04 | 0.04 | 0.04 | -0.00 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 0.79 | 0.02 |
| 2013 | 0.33 | 0.89 | -0.03 |
| 2014 | 0.50 | 1.20 | 0.46 |
| 2015 | 0.16 | 0.63 | -0.01 |
| 2016 | 0.53 | 1.80 | 1.21 |
| 2017 | -0.44 | 0.40 | -0.31 |
| 2018 | 0.64 | 1.37 | 0.69 |
| 2019 | 0.43 | 0.73 | 0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.19 | 0.24 |
