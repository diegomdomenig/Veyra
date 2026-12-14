# dx_split_announce_drift__h20_z

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=20, z].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.67 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0340 / -1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.23 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.80 |
| Sharpe, gross, best half-life | -0.62 |
| **Sharpe, net of 5 bps/side** | **-0.88** |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | -5.01% |
| daily turnover | 9.6% |
| cost-model cost a year | 2.54% |
| long leg / short leg excess return a year | -3.55% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.01 | 0.01 | 0.02 | -0.02 | 0.03 | -0.02 | 0.05 | 0.04 | -0.01 | -0.02 | -0.03 | -0.01 | -0.05 | 0.01 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.14 | -0.80 | -6.10% | 1.64% | 13.1% |
| 2 | -0.88 | -0.62 | -5.01% | 1.21% | 9.6% |
| 5 | -0.93 | -0.71 | -5.05% | 0.94% | 7.5% |
| 10 | -0.96 | -0.76 | -4.68% | 0.73% | 5.8% |
| 20 | -0.89 | -0.70 | -3.68% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.08 | 0.05 | 0.06 | 0.12 | 0.04 | -0.15 | -0.06 | 0.02 | -0.14 | -0.14 | -0.02 | -0.01 | -0.12 | 0.03 | 0.04 | -0.01 | -0.01 | -0.17 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | -0.90 | -1.19 |
| 2013 | -0.25 | -1.58 | -1.86 |
| 2014 | 0.94 | -1.17 | -1.65 |
| 2015 | -0.89 | 0.58 | 0.27 |
| 2016 | -0.18 | -1.08 | -1.32 |
| 2017 | -0.83 | -1.06 | -1.29 |
| 2018 | -1.31 | 0.09 | -0.06 |
| 2019 | 0.87 | -0.24 | -0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.05 | -0.25 |
