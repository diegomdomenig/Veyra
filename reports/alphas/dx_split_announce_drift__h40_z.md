# dx_split_announce_drift__h40_z

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=40, z].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 2.10 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.72 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | -0.94% / 0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 12% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | 0.05 | -0.04 | 0.01 | 0.06 | 0.02 | 0.02 | 0.04 | 0.01 | -0.05 | -0.01 | -0.08 | -0.04 | 0.03 | 0.02 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | -0.72 | -1.04% | 0.22% | 1.8% |
| 2 | -0.29 | -0.13 | -1.10% | 0.37% | 3.0% |
| 5 | -0.28 | -0.11 | -1.03% | 0.35% | 2.8% |
| 10 | -0.29 | -0.13 | -1.06% | 0.33% | 2.6% |
| 20 | -0.35 | -0.19 | -1.18% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 1.09 | 1.24 | 0.86 | 0.92 | 0.67 | 0.69 | 0.84 | 0.87 | 0.58 | 0.45 | 0.72 | 0.70 | 0.60 | 0.27 | 0.25 | 0.37 | 0.27 | 0.43 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 0.39 | 0.16 |
| 2013 | 2.39 | 0.14 | -0.08 |
| 2014 | 0.82 | -0.90 | -1.15 |
| 2015 | -0.20 | -0.26 | -0.38 |
| 2016 | nan | 0.35 | 0.21 |
| 2017 | nan | -1.07 | -1.21 |
| 2018 | nan | -0.14 | -0.27 |
| 2019 | nan | 0.58 | 0.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.93 | 1.36 | 1.56 |
