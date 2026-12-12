# rx_event_inssell_own13f_63

13F common-ownership peers: mean number of insiders selling in the open market (Form 4) over 63 sessions; peers' insider selling predicts higher returns (contrarian).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **0.39** |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.35 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.42% / 0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.09 | -0.07 | 0.07 | 0.18 | 0.52 | 0.07 | 0.50 | -0.08 | -0.24 | -0.38 | -0.33 | -0.43 | 0.26 | 0.58 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.54 | 0.16% | 0.73% | 5.8% |
| 2 | 0.29 | 0.60 | 0.58% | 0.43% | 3.4% |
| 5 | 0.36 | 0.63 | 0.74% | 0.34% | 2.7% |
| 10 | 0.38 | 0.62 | 0.79% | 0.30% | 2.4% |
| 20 | 0.39 | 0.60 | 0.83% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.53 | 0.53 | 0.52 | 0.53 | 0.52 | 0.50 | 0.50 | 0.50 | 0.51 | 0.51 | 0.49 | 0.48 | 0.48 | 0.48 | 0.46 | 0.45 | 0.45 | 0.44 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | nan | n/a | n/a |
| 2013 | 0.23 | 0.16 | -0.08 |
| 2014 | 0.36 | 0.85 | 0.55 |
| 2015 | 0.87 | 1.36 | 1.14 |
| 2016 | -0.42 | -1.41 | -1.61 |
| 2017 | 0.68 | 1.82 | 1.53 |
| 2018 | 1.01 | 1.77 | 1.51 |
| 2019 | 0.84 | 0.63 | 0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.63 | 0.21 |
