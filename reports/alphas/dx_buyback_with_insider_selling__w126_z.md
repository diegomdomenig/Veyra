# dx_buyback_with_insider_selling__w126_z

Repurchases (TTM buybacks / market cap, percentile) times the sign of opportunistic insiders' net open-market trades over the last w sessions: long where the firm buys and insiders buy, short where the firm buys and insiders sell [w=126, z].

Family D, catalogue idea IN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.99 |
| IC t-stat (Newey-West, 10 lags) | -2.82 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, best half-life | -0.09 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.57% / -0.67% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | 0.05 | -0.08 | 0.09 | 0.06 | -0.13 | -0.06 | -0.10 | -0.08 | 0.05 | 0.13 | -0.07 | 0.11 | 0.03 | 0.08 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.09 | -0.78% | 0.43% | 3.4% |
| 2 | -0.69 | -0.18 | -0.79% | 0.33% | 2.6% |
| 5 | -0.70 | -0.22 | -0.80% | 0.30% | 2.4% |
| 10 | -0.74 | -0.28 | -0.85% | 0.28% | 2.2% |
| 20 | -0.82 | -0.38 | -0.94% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.24 | -0.23 | -0.23 | -0.22 | -0.23 | -0.24 | -0.24 | -0.24 | -0.24 | -0.25 | -0.25 | -0.25 | -0.25 | -0.25 | -0.27 | -0.27 | -0.26 | -0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 0.35 | -0.20 |
| 2013 | -0.29 | 0.66 | 0.05 |
| 2014 | -0.42 | -1.38 | -2.10 |
| 2015 | -0.21 | 0.25 | -0.34 |
| 2016 | 0.14 | 0.65 | 0.07 |
| 2017 | -0.42 | -1.15 | -1.74 |
| 2018 | -0.29 | -0.27 | -0.83 |
| 2019 | -0.23 | -0.21 | -0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.20 | -0.39 |
