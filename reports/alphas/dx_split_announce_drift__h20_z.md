# dx_split_announce_drift__h20_z

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=20, z].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 0.42% / -0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 3% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.07 | 0.04 | 0.05 | -0.10 | 0.04 | -0.02 | 0.02 | 0.01 | 0.01 | -0.05 | 0.09 | -0.00 | 0.02 | 0.03 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | -0.18 | -0.23% | 0.10% | 0.8% |
| 2 | -0.23 | -0.08 | -0.79% | 0.30% | 2.4% |
| 5 | -0.38 | -0.21 | -1.13% | 0.27% | 2.2% |
| 10 | -0.63 | -0.43 | -1.50% | 0.25% | 2.0% |
| 20 | -0.76 | -0.54 | -1.63% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.20 | 1.22 | 1.10 | 1.22 | 1.89 | 1.25 | 0.90 | 0.11 | 0.09 | 0.58 | 1.18 | 0.73 | 0.44 | 0.11 | 0.49 | -0.39 | 0.34 | 0.62 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.19 | -0.68 | -0.91 |
| 2013 | nan | 0.66 | 0.48 |
| 2014 | 2.87 | -0.87 | -1.09 |
| 2015 | nan | 0.32 | 0.18 |
| 2016 | nan | 0.09 | -0.05 |
| 2017 | nan | -0.33 | -0.48 |
| 2018 | nan | -0.01 | -0.16 |
| 2019 | nan | -0.23 | -0.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.99 | 0.72 | 0.64 |
