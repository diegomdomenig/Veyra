# dx_tax_loss_owner_calendar__k20_rank

Tax-loss calendar: short year-to-date losers x mutual-fund-adviser 13F share from Oct 15, x retail share (1 - 13F share) from Dec 10; long the same scores (frozen at the month's last close) for the first 20 sessions of November / January [k=20, rank].

Family D, catalogue idea F6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0042 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -1.42 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.79 |
| annual return, net of 5 bps | -2.50% |
| daily turnover | 8.9% |
| cost-model cost a year | 4.58% |
| long leg / short leg excess return a year | 1.23% / -2.40% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.00 | -0.02 | -0.01 | 0.00 | -0.00 | -0.07 | 0.01 | -0.04 | -0.05 | -0.01 | 0.01 | 0.01 | 0.02 | -0.04 | 0.01 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | -0.22 | -0.90% | 0.52% | 4.1% |
| 2 | -0.56 | -0.38 | -4.59% | 1.26% | 10.0% |
| 5 | -0.34 | -0.15 | -2.50% | 1.13% | 8.9% |
| 10 | -0.36 | -0.13 | -1.90% | 0.94% | 7.4% |
| 20 | -0.51 | -0.20 | -1.56% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.42 | -0.65 | -0.66 | -0.53 | -0.47 | -0.50 | -0.16 | -0.39 | -0.24 | 0.12 | -0.11 | -0.09 | 0.22 | 0.04 | 0.30 | 0.29 | 0.25 | 0.22 | 0.39 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | 0.68 | 0.34 |
| 2013 | -0.06 | -0.36 | -0.53 |
| 2014 | -0.83 | -0.78 | -1.02 |
| 2015 | -0.34 | -0.21 | -0.55 |
| 2016 | -0.59 | -1.00 | -1.15 |
| 2017 | 0.26 | 0.07 | -0.16 |
| 2018 | -1.13 | 0.92 | 0.77 |
| 2019 | -0.73 | -0.09 | -0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.75 | -0.43 |
