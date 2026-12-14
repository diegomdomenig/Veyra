# dx_split_announce_drift__h10_z

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=10, z].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -1.39 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0078 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.83 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -1.02 |
| Sharpe, gross, best half-life | -0.52 |
| **Sharpe, net of 5 bps/side** | **-0.83** |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -4.59% |
| daily turnover | 11.6% |
| cost-model cost a year | 3.32% |
| long leg / short leg excess return a year | -2.93% / 0.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 58% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | -0.01 | -0.01 | 0.04 | -0.03 | 0.03 | -0.01 | 0.05 | 0.04 | 0.00 | -0.02 | -0.00 | -0.01 | -0.04 | 0.01 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | -1.02 | -7.34% | 2.16% | 17.1% |
| 2 | -0.83 | -0.52 | -4.59% | 1.46% | 11.6% |
| 5 | -0.94 | -0.68 | -4.65% | 1.05% | 8.3% |
| 10 | -0.96 | -0.73 | -4.18% | 0.76% | 6.1% |
| 20 | -0.88 | -0.66 | -3.24% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.45 | -0.31 | -0.07 | -0.11 | -0.18 | -0.35 | -0.29 | -0.18 | -0.07 | 0.04 | 0.31 | 0.55 | 0.27 | 0.37 | 0.49 | 0.15 | 0.03 | -0.14 | -0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | -1.13 | -1.59 |
| 2013 | -0.07 | -1.66 | -2.03 |
| 2014 | 0.02 | -1.02 | -1.60 |
| 2015 | -0.01 | -0.12 | -0.44 |
| 2016 | -0.60 | -1.32 | -1.56 |
| 2017 | -1.70 | -0.14 | -0.48 |
| 2018 | -1.97 | 0.11 | -0.05 |
| 2019 | -0.69 | 0.90 | 0.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.16 | -0.35 |
