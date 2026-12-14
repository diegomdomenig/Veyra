# dx_buyback_with_insider_selling__w63_rank

Repurchases (TTM buybacks / market cap, percentile) times the sign of opportunistic insiders' net open-market trades over the last w sessions: long where the firm buys and insiders buy, short where the firm buys and insiders sell [w=63, rank].

Family D, catalogue idea IN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.03 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.45% / -0.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.11 | -0.08 | -0.02 | 0.03 | -0.03 | -0.42 | -0.07 | -0.29 | -0.02 | 0.21 | 0.30 | 0.12 | 0.32 | -0.12 | 0.30 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.00 | -0.83% | 0.57% | 4.6% |
| 2 | -0.66 | -0.08 | -0.79% | 0.43% | 3.5% |
| 5 | -0.63 | -0.11 | -0.77% | 0.38% | 3.0% |
| 10 | -0.60 | -0.11 | -0.74% | 0.35% | 2.8% |
| 20 | -0.58 | -0.14 | -0.74% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.16 | -0.19 | -0.19 | -0.17 | -0.18 | -0.19 | -0.19 | -0.20 | -0.18 | -0.18 | -0.18 | -0.18 | -0.18 | -0.17 | -0.16 | -0.18 | -0.18 | -0.19 | -0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 0.07 | -0.35 |
| 2013 | -0.22 | 0.20 | -0.32 |
| 2014 | -0.13 | -1.17 | -1.71 |
| 2015 | -0.31 | -1.41 | -1.84 |
| 2016 | 0.18 | 1.80 | 1.38 |
| 2017 | -0.40 | -1.36 | -1.81 |
| 2018 | -0.32 | -0.21 | -0.62 |
| 2019 | 0.03 | 0.53 | 0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.14 | -0.25 |
