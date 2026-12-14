# dx_split_announce_drift__h40_z

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=40, z].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.51 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0251 / -1.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.05 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.72 |
| Sharpe, gross, best half-life | -0.72 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -3.65% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | -2.27% / -0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.01 | 0.00 | -0.00 | -0.06 | 0.02 | -0.01 | 0.05 | 0.06 | -0.06 | 0.03 | 0.00 | -0.00 | -0.09 | 0.02 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | -0.72 | -5.27% | 1.16% | 9.2% |
| 2 | -0.97 | -0.76 | -5.20% | 0.90% | 7.2% |
| 5 | -1.09 | -0.89 | -5.52% | 0.75% | 5.9% |
| 10 | -1.06 | -0.87 | -4.96% | 0.62% | 4.9% |
| 20 | -0.91 | -0.72 | -3.65% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.06 | 0.01 | -0.03 | -0.00 | 0.02 | -0.08 | -0.07 | -0.11 | -0.21 | -0.22 | -0.19 | -0.27 | -0.35 | -0.29 | -0.26 | -0.21 | -0.22 | -0.24 | -0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.09 | -0.85 | -1.05 |
| 2013 | 0.54 | -0.32 | -0.56 |
| 2014 | 0.88 | -0.35 | -0.60 |
| 2015 | -0.34 | 0.38 | 0.22 |
| 2016 | -0.10 | -2.53 | -2.74 |
| 2017 | -0.61 | -1.42 | -1.61 |
| 2018 | -1.34 | -1.00 | -1.15 |
| 2019 | -0.32 | -0.01 | -0.17 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.03 | -0.13 |
