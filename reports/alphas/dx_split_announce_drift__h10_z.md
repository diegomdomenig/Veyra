# dx_split_announce_drift__h10_z

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=10, z].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0066 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.11 |
| **Sharpe, net of 5 bps/side** | **-0.04** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 0.4% |
| cost-model cost a year | 0.15% |
| long leg / short leg excess return a year | 0.07% / -0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 1% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.01 | 0.03 | -0.00 | 0.02 | -0.01 | 0.02 | 0.01 | 0.04 | 0.00 | 0.00 | 0.01 | -0.01 | 0.01 | 0.01 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.11 | -0.02% | 0.05% | 0.4% |
| 2 | -0.80 | -0.63 | -2.19% | 0.26% | 2.0% |
| 5 | -0.89 | -0.71 | -2.31% | 0.25% | 2.0% |
| 10 | -0.89 | -0.71 | -2.32% | 0.25% | 2.0% |
| 20 | -0.88 | -0.70 | -2.32% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.66 | 0.44 | 0.83 | 0.54 | 0.16 | 2.02 | 1.39 | 0.33 | -1.58 | -0.27 | -0.52 | -0.13 | -0.08 | 1.01 | 0.43 | 2.20 | 1.00 | 1.57 | 1.22 | 1.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.17 | 0.39 | 0.06 |
| 2013 | nan | n/a | n/a |
| 2014 | -8.57 | -1.00 | -1.29 |
| 2015 | nan | n/a | n/a |
| 2016 | nan | n/a | n/a |
| 2017 | nan | n/a | n/a |
| 2018 | nan | n/a | n/a |
| 2019 | nan | n/a | n/a |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.10 | 1.34 | 0.00 |
