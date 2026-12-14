# dx_insider_opportunistic__w42_rank

Opportunistic insiders' net open-market purchases (P - S value; owners who traded in each of the 3 previous years but never in one common month) over the last w sessions, over market cap [w=42, rank].

Family D, catalogue idea IN2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.17 |
| IC t-stat (Newey-West, 10 lags) | 0.51 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.04 |
| **Sharpe, net of 5 bps/side** | **-0.56** |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 4.8% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year | 0.38% / -0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.12 | -0.12 | 0.01 | -0.00 | -0.02 | -0.51 | -0.05 | -0.32 | -0.02 | 0.18 | 0.32 | 0.19 | 0.34 | -0.15 | 0.39 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.14 | -0.85% | 0.80% | 6.4% |
| 2 | -0.56 | 0.04 | -0.80% | 0.60% | 4.8% |
| 5 | -0.60 | -0.07 | -0.87% | 0.52% | 4.1% |
| 10 | -0.61 | -0.15 | -0.92% | 0.45% | 3.6% |
| 20 | -0.58 | -0.18 | -0.91% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | -0.01 | -0.02 | -0.01 | -0.01 | -0.04 | -0.04 | -0.07 | -0.04 | -0.02 | -0.03 | -0.02 | -0.02 | -0.02 | -0.03 | -0.01 | -0.01 | -0.02 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 0.94 | 0.35 |
| 2013 | 0.13 | -0.32 | -1.04 |
| 2014 | 0.14 | -0.79 | -1.54 |
| 2015 | 0.08 | -1.99 | -2.54 |
| 2016 | -0.16 | 1.92 | 1.33 |
| 2017 | -0.20 | -0.82 | -1.41 |
| 2018 | -0.14 | -0.39 | -1.00 |
| 2019 | 0.33 | 1.39 | 0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.02 | -0.09 |
