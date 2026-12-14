# dx_buyback_with_insider_selling__w252_z

Repurchases (TTM buybacks / market cap, percentile) times the sign of opportunistic insiders' net open-market trades over the last w sessions: long where the firm buys and insiders buy, short where the firm buys and insiders sell [w=252, z].

Family D, catalogue idea IN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -1.48 |
| IC t-stat (Newey-West, 10 lags) | -4.15 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.69 |
| Sharpe, gross, best half-life | -0.55 |
| **Sharpe, net of 5 bps/side** | **-0.96** |
| Sharpe, net, traded one session later | -0.94 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.29% |
| long leg / short leg excess return a year | 0.26% / -0.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.06 | 0.09 | -0.10 | 0.09 | 0.03 | 0.05 | -0.06 | -0.04 | -0.02 | 0.00 | 0.12 | -0.19 | 0.08 | 0.08 | 0.08 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.69 | -1.45% | 0.36% | 2.8% |
| 2 | -1.10 | -0.67 | -1.33% | 0.28% | 2.2% |
| 5 | -1.04 | -0.62 | -1.25% | 0.26% | 2.0% |
| 10 | -1.00 | -0.59 | -1.20% | 0.24% | 1.9% |
| 20 | -0.96 | -0.55 | -1.14% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.31 | -0.30 | -0.30 | -0.30 | -0.30 | -0.30 | -0.29 | -0.28 | -0.28 | -0.27 | -0.28 | -0.28 | -0.29 | -0.29 | -0.30 | -0.31 | -0.31 | -0.31 | -0.31 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | 0.21 | -0.15 |
| 2013 | -0.54 | 0.31 | -0.11 |
| 2014 | -0.60 | -2.53 | -3.02 |
| 2015 | -0.30 | 0.38 | -0.01 |
| 2016 | -0.21 | -0.97 | -1.36 |
| 2017 | -0.39 | -1.38 | -1.81 |
| 2018 | -0.18 | -0.10 | -0.49 |
| 2019 | -0.26 | -0.98 | -1.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.33 | -0.45 |
