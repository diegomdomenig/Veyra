# dx_buyback_with_insider_selling__w252_rank

Repurchases (TTM buybacks / market cap, percentile) times the sign of opportunistic insiders' net open-market trades over the last w sessions: long where the firm buys and insiders buy, short where the firm buys and insiders sell [w=252, rank].

Family D, catalogue idea IN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -1.64 |
| IC t-stat (Newey-West, 10 lags) | -4.63 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.57 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-0.86** |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.29% |
| long leg / short leg excess return a year | 0.24% / -0.71% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.07 | 0.06 | -0.09 | 0.08 | 0.01 | 0.01 | -0.08 | -0.09 | -0.01 | 0.04 | 0.15 | -0.17 | 0.12 | 0.03 | 0.09 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | -0.57 | -1.26% | 0.34% | 2.7% |
| 2 | -1.00 | -0.55 | -1.15% | 0.27% | 2.2% |
| 5 | -0.94 | -0.50 | -1.08% | 0.25% | 2.0% |
| 10 | -0.91 | -0.48 | -1.03% | 0.24% | 1.9% |
| 20 | -0.86 | -0.43 | -0.98% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.35 | -0.34 | -0.34 | -0.33 | -0.34 | -0.34 | -0.33 | -0.32 | -0.32 | -0.31 | -0.31 | -0.32 | -0.32 | -0.33 | -0.33 | -0.34 | -0.35 | -0.35 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | 0.63 | 0.24 |
| 2013 | -0.58 | 0.05 | -0.39 |
| 2014 | -0.59 | -2.10 | -2.59 |
| 2015 | -0.37 | -0.04 | -0.45 |
| 2016 | -0.21 | -0.63 | -1.03 |
| 2017 | -0.52 | -1.67 | -2.10 |
| 2018 | -0.18 | 0.10 | -0.31 |
| 2019 | -0.31 | -0.30 | -0.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | -0.35 | -0.45 |
