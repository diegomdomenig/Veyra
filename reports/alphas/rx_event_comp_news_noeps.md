# rx_event_comp_news_noeps

rx_event_comp_news without the EPS-surprise leg (Benzinga actual/estimate come from a latest snapshot, so may carry revisions): news-peer earnings-day returns and peer guidance.

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.20 |
| Sharpe, gross, best half-life | 1.18 |
| **Sharpe, net of 5 bps/side** | **0.66** |
| Sharpe, net, traded one session later | 0.65 |
| Sharpe, net of the cost model ($100M) | 0.59 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 0.94% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | -0.04 | 0.08 | 0.03 | -0.05 | 0.43 | 0.03 | 0.18 | 0.15 | -0.17 | -0.21 | -0.10 | -0.11 | 0.08 | 0.26 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 1.20 | 0.17% | 1.11% | 8.8% |
| 2 | 0.48 | 1.20 | 0.62% | 0.68% | 5.4% |
| 5 | 0.62 | 1.22 | 0.81% | 0.53% | 4.2% |
| 10 | 0.66 | 1.18 | 0.87% | 0.44% | 3.5% |
| 20 | 0.64 | 1.10 | 0.87% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.33 | 0.32 | 0.33 | 0.34 | 0.35 | 0.35 | 0.33 | 0.33 | 0.34 | 0.34 | 0.32 | 0.32 | 0.32 | 0.30 | 0.30 | 0.31 | 0.33 | 0.32 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 2.15 | 1.62 |
| 2013 | 0.25 | 1.65 | 1.01 |
| 2014 | 0.41 | 1.79 | 1.19 |
| 2015 | 0.74 | 1.41 | 0.96 |
| 2016 | 0.01 | 0.06 | -0.41 |
| 2017 | -0.05 | 0.85 | 0.31 |
| 2018 | 0.45 | 1.44 | 0.95 |
| 2019 | 0.42 | 0.39 | -0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.43 | 0.24 |
