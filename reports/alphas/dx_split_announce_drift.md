# dx_split_announce_drift

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=20, rank].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0275 / -1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.26 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.82 |
| Sharpe, gross, best half-life | -0.62 |
| **Sharpe, net of 5 bps/side** | **-0.90** |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -5.33% |
| daily turnover | 11.2% |
| cost-model cost a year | 3.78% |
| long leg / short leg excess return a year | -4.01% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.01 | 0.01 | 0.03 | 0.01 | 0.03 | -0.01 | 0.07 | 0.03 | -0.01 | -0.01 | -0.05 | -0.01 | -0.05 | 0.01 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | -0.82 | -6.40% | 1.68% | 13.3% |
| 2 | -0.90 | -0.62 | -5.33% | 1.41% | 11.2% |
| 5 | -0.92 | -0.69 | -5.21% | 1.04% | 8.3% |
| 10 | -0.96 | -0.75 | -4.97% | 0.80% | 6.3% |
| 20 | -1.00 | -0.81 | -4.54% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.06 | 0.07 | 0.07 | 0.12 | 0.01 | -0.14 | -0.07 | 0.01 | -0.16 | -0.14 | -0.02 | -0.02 | -0.13 | 0.03 | 0.03 | -0.01 | -0.02 | -0.17 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | -0.91 | -1.16 |
| 2013 | -0.22 | -1.93 | -2.23 |
| 2014 | 0.89 | -1.21 | -1.69 |
| 2015 | -0.91 | 0.59 | 0.28 |
| 2016 | -0.18 | -0.57 | -0.85 |
| 2017 | -0.86 | -0.97 | -1.22 |
| 2018 | -1.31 | 0.74 | 0.54 |
| 2019 | 0.87 | -1.10 | -1.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.04 | -0.26 |
