# dx_split_announce_drift__h10_rank

Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two tickers), linear decay over h sessions [h=10, rank].

Family D, catalogue idea EV9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.66 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -1.02 |
| Sharpe, gross, best half-life | -0.67 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -4.47% |
| daily turnover | 7.5% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year | -3.08% / -0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | -0.01 | 0.01 | 0.02 | -0.03 | 0.02 | -0.01 | 0.08 | 0.05 | -0.04 | -0.01 | -0.03 | 0.00 | -0.06 | 0.02 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.48 | -1.02 | -7.34% | 2.16% | 17.1% |
| 2 | -0.95 | -0.59 | -5.52% | 1.87% | 14.8% |
| 5 | -0.93 | -0.64 | -4.91% | 1.28% | 10.1% |
| 10 | -0.91 | -0.67 | -4.47% | 0.95% | 7.5% |
| 20 | -0.96 | -0.74 | -4.18% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.45 | -0.30 | -0.07 | -0.11 | -0.18 | -0.34 | -0.30 | -0.17 | -0.07 | 0.03 | 0.31 | 0.55 | 0.26 | 0.37 | 0.49 | 0.16 | 0.03 | -0.14 | -0.49 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | -0.99 | -1.26 |
| 2013 | -0.08 | -1.30 | -1.57 |
| 2014 | 0.03 | -1.48 | -1.88 |
| 2015 | -0.01 | 0.66 | 0.40 |
| 2016 | -0.60 | -1.64 | -1.86 |
| 2017 | -1.69 | -1.07 | -1.34 |
| 2018 | -1.96 | 0.02 | -0.13 |
| 2019 | -0.69 | -0.07 | -0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.16 | -0.34 |
