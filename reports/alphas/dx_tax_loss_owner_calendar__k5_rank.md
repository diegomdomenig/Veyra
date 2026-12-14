# dx_tax_loss_owner_calendar__k5_rank

Tax-loss calendar: short year-to-date losers x mutual-fund-adviser 13F share from Oct 15, x retail share (1 - 13F share) from Dec 10; long the same scores (frozen at the month's last close) for the first 5 sessions of November / January [k=5, rank].

Family D, catalogue idea F6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **0.20** |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year | 1.35% / 0.12% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.00 | 0.01 | 0.01 | 0.03 | 0.10 | 0.28 | -0.01 | 0.22 | -0.02 | -0.17 | -0.16 | -0.14 | -0.10 | 0.03 | 0.14 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.08 | -0.45% | 0.49% | 3.9% |
| 2 | -0.70 | -0.51 | -5.91% | 1.32% | 10.5% |
| 5 | -0.53 | -0.35 | -4.17% | 1.13% | 9.0% |
| 10 | 0.13 | 0.29 | 0.85% | 0.79% | 6.3% |
| 20 | 0.20 | 0.44 | 0.67% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.65 | -0.61 | -0.46 | -0.56 | -0.53 | 0.25 | -0.39 | 0.09 | 0.57 | 0.32 | 0.30 | 0.98 | 0.36 | 0.82 | 0.91 | 0.64 | 0.58 | 0.99 | 0.59 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 1.07 | 0.73 |
| 2013 | 0.18 | 0.11 | -0.16 |
| 2014 | -0.66 | 0.45 | 0.12 |
| 2015 | 0.81 | 1.45 | 1.07 |
| 2016 | -0.49 | -0.32 | -0.50 |
| 2017 | -0.17 | 0.23 | 0.01 |
| 2018 | -0.32 | 0.94 | 0.71 |
| 2019 | 0.60 | 0.58 | 0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | -0.24 | 0.27 |
