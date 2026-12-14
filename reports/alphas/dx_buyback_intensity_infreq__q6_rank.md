# dx_buyback_intensity_infreq__q6_rank

Infrequent repurchaser's buyback: last quarter's repurchases / market cap x (1 - share of the previous q quarters with a repurchase); missing repurchase = 0 in quarters with CFO [q=6, rank].

Family D, catalogue idea CA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.53 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.13% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | 0.79% / -0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.22 | 0.15 | -0.07 | -0.16 | -0.19 | 0.02 | -0.14 | 0.11 | 0.13 | 0.09 | 0.31 | 0.15 | -0.09 | 0.17 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.33 | -0.21% | 0.37% | 3.0% |
| 2 | -0.10 | 0.35 | -0.13% | 0.31% | 2.5% |
| 5 | -0.11 | 0.32 | -0.14% | 0.29% | 2.3% |
| 10 | -0.12 | 0.30 | -0.15% | 0.27% | 2.2% |
| 20 | -0.11 | 0.30 | -0.14% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.29 | -0.29 | -0.30 | -0.29 | -0.30 | -0.30 | -0.30 | -0.29 | -0.29 | -0.29 | -0.29 | -0.27 | -0.29 | -0.29 | -0.31 | -0.29 | -0.29 | -0.28 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.49 | 0.52 | 0.07 |
| 2013 | -0.68 | -0.56 | -1.05 |
| 2014 | -0.14 | -1.50 | -1.97 |
| 2015 | -1.06 | -0.40 | -0.85 |
| 2016 | 0.45 | 2.16 | 1.74 |
| 2017 | -0.51 | 0.17 | -0.36 |
| 2018 | 0.22 | 1.25 | 0.79 |
| 2019 | -0.11 | 0.60 | 0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.32 | -0.43 |
