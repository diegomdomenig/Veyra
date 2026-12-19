# r2_fc34_tenq_news_composite__rec

Component alone: -SUR(receivables / revenue_q) clipped +-3, residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 19% / 30% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.79 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.51% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.50 |
| residual Sharpe after momentum and reversal | 0.57 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.46 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 2.43 | 1.99 |
| P&L t-stat, gross, unsmoothed | 1.69 | 1.63 |
| Sharpe, gross, best-net half-life | -0.09 | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.57** | 0.00 | -0.04 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.57 | 0.00 | -0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.07 | -0.02 | 0.00 | -0.06 | 0.05 | 0.02 | -0.13 | 0.01 | 0.05 | 0.01 | 0.03 | 0.07 | -0.05 | 0.05 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.52 | -1.99% | 3.10% | 24.6% |
| 2 | -0.69 | 0.29 | -1.59% | 2.04% | 16.2% |
| 5 | -0.87 | 0.05 | -1.56% | 1.42% | 11.3% |
| 10 | -0.76 | -0.06 | -1.13% | 0.79% | 6.3% |
| 20 | -0.62 | -0.10 | -0.92% | 0.52% | 4.1% |
| 40 | -0.55 | -0.11 | -0.82% | 0.40% | 3.2% |
| 60 | -0.49 | -0.09 | -0.74% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.06 | 0.05 | 0.06 | 0.02 | -0.00 | 0.00 | -0.03 | -0.01 | -0.01 | -0.02 | 0.01 | 0.03 | 0.03 | 0.06 | 0.07 | 0.07 | 0.05 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.77 | -0.48 | 0.77 | -0.48 | 0.91 | 0.59 |
| 2013 | 0.18 | 0.84 | -0.77 | 0.84 | -0.77 | 1.24 | 0.74 |
| 2014 | 0.33 | 2.22 | 0.56 | 2.22 | 0.56 | 1.03 | 0.59 |
| 2015 | 0.12 | -1.01 | -2.53 | -1.01 | -2.53 | -0.67 | -1.09 |
| 2016 | 0.20 | 0.99 | -0.48 | 0.99 | -0.48 | -1.04 | -1.46 |
| 2017 | 0.30 | 2.21 | 1.02 | 2.21 | 1.02 | -0.38 | -0.77 |
| 2018 | 0.18 | 0.02 | -1.38 | 0.02 | -1.38 | -0.04 | -0.44 |
| 2019 | 0.18 | 1.50 | -0.00 | 1.50 | -0.00 | 0.09 | -0.36 |
| 2020 | -0.16 | -1.06 | -1.97 | -1.06 | -1.97 | -1.98 | -2.38 |
| 2021 | -0.24 | -0.25 | -1.49 | -0.25 | -1.49 | 0.38 | -0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 36% of the gross P&L (19% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.21% against 1.32%).
- Against the market: long side 0.42% a year (Sharpe 0.18), short side 0.87% (Sharpe 0.35; positive = its names lagged the market); long share 32%. Raw: long 6.72%, short -5.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.75% | 0.42 | 0.24 |
| mid | 16% | 0.22% | 0.13 | 0.26 |
| high | 27% | 0.36% | 0.23 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | 0.190% | 14.4% | 386 |
| CMTL@2004-01-02 | CMTL | 0.188% | 14.2% | 625 |
| PAY@2005-04-29 | PAY | 0.169% | 12.8% | 417 |
| KFY@2004-01-02 | KFY | -0.157% | -11.9% | 624 |
| GCO@2004-01-02 | GCO | 0.139% | 10.5% | 647 |
| TPNL@2018-08-10 | PAYS | -0.138% | -10.4% | 100 |
| HQY@2014-07-31 | HQY | -0.131% | -9.9% | 426 |
| SMTC@2004-01-02 | SMTC | 0.131% | 9.9% | 680 |
| AVGO@2009-08-06 | AVGO | 0.125% | 9.5% | 336 |
| AMBA@2012-10-10 | AMBA | -0.121% | -9.1% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00591 | 151.2% | 0.8933% | 6.8% |  |
| 2020-04-08 | GCO@2004-01-02 | GCO | 0.03728 | 23.9% | 0.8892% | 6.7% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | 0.04284 | 20.2% | 0.8664% | 6.6% |  |
| 2020-12-22 | SPWH@2014-04-17 | SPWH | 0.01600 | 39.6% | 0.6336% | 4.8% |  |
| 2020-06-29 | VVI@2004-01-02 | VVI | 0.03292 | 18.2% | 0.5978% | 4.5% |  |
| 2017-09-29 | CMTL@2004-01-02 | CMTL | 0.03554 | 16.6% | 0.5893% | 4.5% |  |
| 2012-03-29 | PSS@2004-01-02 | PSS | -0.06708 | 8.4% | -0.5638% | -4.3% |  |
| 2020-04-07 | GCO@2004-01-02 | GCO | 0.03571 | 15.6% | 0.5558% | 4.2% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01222 | 42.6% | -0.5208% | -3.9% |  |
| 2016-01-08 | CONN@2004-01-02 | CONN | -0.03313 | -15.2% | 0.5030% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.18 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **83,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
