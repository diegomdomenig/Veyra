# dx_roic_reinvestment__q4_rank

Incremental ROIC x reinvestment: rank of (change in TTM operating income / change in invested capital) times rank of invested-capital growth over q quarters, for firms whose invested capital (assets - current liabilities - cash) grew over 15% [q=4, rank].

Family D, catalogue idea FN13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.19 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year | 0.32% / 0.27% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 21% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.01 | 0.07 | -0.03 | 0.02 | 0.06 | 0.21 | -0.01 | 0.10 | -0.04 | -0.11 | -0.08 | 0.03 | 0.01 | 0.23 | 0.12 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.19 | -0.29% | 0.69% | 5.4% |
| 2 | -0.42 | -0.11 | -0.77% | 0.32% | 2.5% |
| 5 | -0.42 | -0.13 | -0.78% | 0.30% | 2.4% |
| 10 | -0.42 | -0.13 | -0.78% | 0.29% | 2.3% |
| 20 | -0.43 | -0.14 | -0.78% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.40 | 0.43 | 0.40 | 0.38 | 0.35 | 0.36 | 0.35 | 0.35 | 0.34 | 0.34 | 0.31 | 0.29 | 0.33 | 0.32 | 0.33 | 0.31 | 0.27 | 0.27 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.65 | 0.78 | 0.49 |
| 2013 | 0.39 | -0.08 | -0.41 |
| 2014 | -0.11 | -0.92 | -1.22 |
| 2015 | 0.83 | 1.02 | 0.75 |
| 2016 | 0.05 | 0.25 | 0.00 |
| 2017 | 0.73 | 0.33 | 0.04 |
| 2018 | 0.70 | 0.46 | 0.19 |
| 2019 | 0.09 | -0.48 | -0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.42 | 0.60 |
