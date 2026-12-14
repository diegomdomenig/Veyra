# dx_split_announce_drift__h40_rank

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=40, rank].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.71 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.65 |
| Sharpe, gross, best half-life | -0.65 |
| **Sharpe, net of 5 bps/side** | **-0.92** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -4.90% |
| daily turnover | 9.7% |
| cost-model cost a year | 3.48% |
| long leg / short leg excess return a year | -2.80% / -0.65% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.03 | -0.00 | 0.01 | 0.00 | 0.03 | -0.02 | 0.10 | 0.03 | -0.01 | -0.00 | -0.05 | -0.02 | -0.05 | 0.02 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | -0.65 | -4.90% | 1.22% | 9.7% |
| 2 | -1.09 | -0.86 | -5.82% | 0.98% | 7.8% |
| 5 | -1.12 | -0.92 | -5.70% | 0.77% | 6.1% |
| 10 | -1.10 | -0.92 | -5.24% | 0.63% | 5.0% |
| 20 | -0.97 | -0.79 | -4.03% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.08 | 0.02 | -0.06 | 0.02 | 0.03 | -0.12 | -0.12 | -0.16 | -0.24 | -0.24 | -0.21 | -0.28 | -0.37 | -0.33 | -0.29 | -0.19 | -0.21 | -0.23 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.10 | -0.99 | -1.29 |
| 2013 | 0.45 | -1.21 | -1.62 |
| 2014 | 0.78 | -0.57 | -0.99 |
| 2015 | -0.46 | 1.36 | 1.07 |
| 2016 | -0.09 | -1.63 | -1.93 |
| 2017 | -0.62 | -1.00 | -1.25 |
| 2018 | -1.37 | -0.44 | -0.64 |
| 2019 | -0.32 | -0.97 | -1.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.02 | -0.18 |
