# dx_rumor_fade__h20_rank

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=20, rank].

Family D, catalogue idea NW6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.14 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, best half-life | 1.45 |
| **Sharpe, net of 5 bps/side** | **0.95** |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 4.00% |
| daily turnover | 14.9% |
| cost-model cost a year | 4.95% |
| long leg / short leg excess return a year | -0.16% / 6.26% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.15 | 0.01 | -0.03 | -0.02 | -0.10 | -0.02 | -0.02 | -0.04 | -0.07 | 0.04 | 0.01 | 0.12 | -0.03 | -0.04 | 0.06 | 0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.95 | 1.45 | 4.00% | 1.88% | 14.9% |
| 2 | 0.88 | 1.25 | 3.44% | 1.21% | 9.6% |
| 5 | 0.84 | 1.17 | 3.08% | 0.96% | 7.6% |
| 10 | 0.78 | 1.08 | 2.60% | 0.76% | 6.0% |
| 20 | 0.65 | 0.92 | 2.00% | 0.57% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.28 | -0.31 | -0.26 | -0.25 | -0.25 | -0.30 | -0.31 | -0.33 | -0.31 | -0.31 | -0.41 | -0.42 | -0.39 | -0.44 | -0.41 | -0.33 | -0.40 | -0.32 | -0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.72 | 3.47 | 2.94 |
| 2013 | -0.21 | 3.06 | 2.49 |
| 2014 | -0.80 | 1.67 | 1.21 |
| 2015 | -0.87 | 0.92 | 0.37 |
| 2016 | 0.71 | 2.33 | 1.86 |
| 2017 | -0.34 | -0.10 | -0.63 |
| 2018 | 0.46 | -0.07 | -0.58 |
| 2019 | -0.14 | 0.45 | -0.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.42 | 0.02 |
