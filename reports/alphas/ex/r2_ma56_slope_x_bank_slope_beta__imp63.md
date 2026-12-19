# r2_ma56_slope_x_bank_slope_beta__imp63

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): under-reaction form over 63 sessions.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 11% / 133% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.05 |
| residual Sharpe after momentum and reversal | 0.08 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.02 |
| rank IC x 100 | 0.00 | 0.04 |
| IC t-stat | 0.11 | 0.68 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.17 |
| Sharpe, gross, best-net half-life | 0.04 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.28 |
| best-net half-life | 20 | 20 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.08** | -0.01 | 0.06 | 0.01 |
| unsmoothed (h0) | 0.15 | 0.08 | -0.01 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.02 | -0.02 | -0.03 | -0.08 | -0.08 | 0.14 | -0.07 | -0.01 | 0.08 | -0.03 | 0.06 | -0.03 | -0.07 | 0.05 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.15 | -1.67% | 1.73% | 13.8% |
| 2 | -0.68 | -0.05 | -1.52% | 1.16% | 9.2% |
| 5 | -0.69 | -0.15 | -1.50% | 0.91% | 7.2% |
| 10 | -0.59 | -0.11 | -1.25% | 0.76% | 6.1% |
| 20 | -0.34 | 0.04 | -0.74% | 0.56% | 4.5% |
| 40 | -0.51 | -0.21 | -1.19% | 0.45% | 3.6% |
| 60 | -0.40 | -0.11 | -0.91% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.05 | -0.02 | -0.03 | -0.05 | -0.04 | -0.06 | -0.05 | -0.04 | -0.04 | -0.04 | -0.01 | -0.02 | 0.01 | -0.00 | -0.03 | -0.01 | -0.00 | 0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.78 | -0.37 | 0.78 | -0.37 | 0.10 | -0.23 |
| 2013 | 0.10 | 0.52 | -1.07 | 0.52 | -1.07 | 0.86 | 0.25 |
| 2014 | 0.13 | 1.14 | 0.11 | 1.14 | 0.11 | 1.08 | 0.66 |
| 2015 | 0.18 | 0.16 | -0.97 | 0.16 | -0.97 | -0.88 | -1.30 |
| 2016 | -0.10 | 0.15 | -0.75 | 0.15 | -0.75 | -1.22 | -1.52 |
| 2017 | 0.08 | 1.36 | 0.34 | 1.36 | 0.34 | 0.57 | 0.16 |
| 2018 | -0.06 | -0.72 | -2.81 | -0.72 | -2.81 | 0.15 | -0.55 |
| 2019 | -0.00 | -0.22 | -0.89 | -0.22 | -0.89 | -0.79 | -1.09 |
| 2020 | -0.23 | -0.78 | -1.23 | -0.78 | -1.23 | 0.55 | 0.25 |
| 2021 | 0.05 | 0.52 | 0.06 | 0.52 | 0.06 | 0.32 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: 4% of the gross P&L (11% of the absolute contributions); top 10 names: 133%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.26% against 0.31%).
- Against the market: long side 0.76% a year (Sharpe 0.16), short side -0.44% (Sharpe -0.09; positive = its names lagged the market); long share 242%. Raw: long 8.64%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 0.31% | 0.20 | 0.39 |
| mid | -14% | -0.04% | -0.03 | 0.33 |
| high | 15% | 0.05% | 0.03 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVZ@2004-01-02 | IVZ | 0.127% | 40.4% | 2517 |
| PRSP@2004-01-02 | PB | 0.112% | 35.6% | 2517 |
| FII@2004-01-02 | FHI | -0.110% | -34.9% | 2517 |
| BEN@2004-01-02 | BEN | 0.099% | 31.4% | 2517 |
| TCB@2004-01-02 |  | 0.098% | 31.0% | 2376 |
| AMG@2004-01-02 | AMG | 0.097% | 30.9% | 2517 |
| PRU@2004-01-02 | PRU | 0.096% | 30.6% | 2517 |
| PJC@2004-01-02 | PIPR | -0.096% | -30.5% | 2517 |
| COWN@2006-07-13 | COWN | -0.096% | -30.5% | 442 |
| GS@2004-01-02 | GS | 0.090% | 28.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00692 | 92.6% | 0.6406% | 20.4% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01168 | 47.9% | 0.5600% | 17.8% |  |
| 2021-07-29 | LC@2014-12-11 | LC | -0.01060 | 47.8% | -0.5067% | -16.1% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00621 | -54.7% | -0.3396% | -10.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00623 | 50.4% | 0.3144% | 10.0% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00776 | -38.7% | -0.3004% | -9.5% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00743 | 37.3% | 0.2773% | 8.8% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.00821 | 33.0% | 0.2713% | 8.6% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00626 | -42.9% | -0.2684% | -8.5% |  |
| 2013-05-06 | MBI@2004-01-02 | MBI | 0.00572 | 45.4% | 0.2595% | 8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.02 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **74,307**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
