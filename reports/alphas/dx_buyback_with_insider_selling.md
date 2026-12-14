# dx_buyback_with_insider_selling

Repurchases (TTM buybacks / market cap, percentile) times the sign of opportunistic insiders' net open-market trades over the last w sessions: long where the firm buys and insiders buy, short where the firm buys and insiders sell [w=126, rank].

Family D, catalogue idea IN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -1.28 |
| IC t-stat (Newey-West, 10 lags) | -3.60 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, best half-life | -0.00 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.56% |
| long leg / short leg excess return a year | 0.46% / -0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.08 | -0.02 | -0.05 | 0.06 | 0.03 | -0.27 | -0.06 | -0.21 | -0.05 | 0.13 | 0.21 | 0.01 | 0.21 | -0.04 | 0.15 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.00 | -0.67% | 0.42% | 3.3% |
| 2 | -0.60 | -0.10 | -0.70% | 0.33% | 2.6% |
| 5 | -0.62 | -0.15 | -0.72% | 0.30% | 2.3% |
| 10 | -0.67 | -0.21 | -0.77% | 0.28% | 2.2% |
| 20 | -0.74 | -0.30 | -0.86% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.30 | -0.32 | -0.31 | -0.30 | -0.30 | -0.31 | -0.31 | -0.31 | -0.31 | -0.31 | -0.31 | -0.31 | -0.32 | -0.32 | -0.32 | -0.33 | -0.33 | -0.33 | -0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.07 | 0.32 | -0.22 |
| 2013 | -0.38 | 0.29 | -0.32 |
| 2014 | -0.47 | -1.09 | -1.80 |
| 2015 | -0.39 | -0.35 | -0.92 |
| 2016 | 0.18 | 1.28 | 0.74 |
| 2017 | -0.57 | -1.62 | -2.20 |
| 2018 | -0.35 | 0.19 | -0.37 |
| 2019 | -0.27 | 0.48 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.24 | -0.43 |
