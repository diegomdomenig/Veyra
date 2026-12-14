# dx_buyback_intensity_infreq__q24_rank

Infrequent repurchaser's buyback: last quarter's repurchases / market cap x (1 - share of the previous q quarters with a repurchase); missing repurchase = 0 in quarters with CFO [q=24, rank].

Family D, catalogue idea CA1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.84% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | -0.24 | 0.14 | -0.06 | -0.16 | -0.25 | 0.02 | -0.16 | 0.08 | 0.15 | 0.12 | 0.40 | 0.16 | -0.15 | 0.25 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.55 | 0.10% | 0.36% | 2.8% |
| 2 | 0.17 | 0.60 | 0.22% | 0.29% | 2.3% |
| 5 | 0.16 | 0.57 | 0.20% | 0.27% | 2.2% |
| 10 | 0.13 | 0.54 | 0.17% | 0.26% | 2.1% |
| 20 | 0.11 | 0.50 | 0.14% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.02 | 0.02 | 0.01 | 0.03 | 0.02 | 0.03 | 0.02 | 0.03 | 0.04 | 0.03 | 0.02 | 0.03 | 0.04 | 0.04 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 0.07 | -0.39 |
| 2013 | 0.07 | 0.72 | 0.19 |
| 2014 | 0.20 | -0.13 | -0.64 |
| 2015 | -0.67 | -1.38 | -1.78 |
| 2016 | 0.46 | 2.33 | 1.96 |
| 2017 | 0.09 | 0.95 | 0.47 |
| 2018 | -0.12 | 0.50 | 0.11 |
| 2019 | 0.11 | 1.53 | 1.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.06 | 0.07 |
