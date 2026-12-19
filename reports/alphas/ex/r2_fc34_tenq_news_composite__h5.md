# r2_fc34_tenq_news_composite__h5

The main at DECAY 5 (from FC31-FC33: the 10-Q's news is priced within 3-5 sessions); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 19% / 21% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 3.26 |
| IC t-stat (Newey-West, 10 lags) | 5.94 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0156 / 5.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.28 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / -0.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.95 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.95 |
| residual Sharpe after momentum and reversal | 1.07 | 0.96 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.97 |
| rank IC x 100 | 0.45 | 0.46 |
| IC t-stat | 5.94 | 5.89 |
| P&L t-stat, gross, unsmoothed | 3.28 | 2.85 |
| Sharpe, gross, best-net half-life | 0.59 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.15 |
| best-net half-life | 40 | 40 |
| style R² | 0.08 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.07** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 1.10 | 1.07 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.04 | -0.05 | -0.00 | -0.02 | -0.01 | 0.01 | 0.09 | -0.21 | 0.03 | 0.04 | 0.01 | 0.05 | 0.05 | 0.07 | 0.08 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 1.10 | -1.29% | 3.92% | 31.1% |
| 2 | -0.44 | 0.74 | -0.96% | 2.42% | 19.2% |
| 5 | -0.52 | 0.63 | -0.85% | 1.71% | 13.5% |
| 10 | -0.57 | 0.55 | -0.85% | 1.46% | 11.6% |
| 20 | -0.11 | 0.52 | -0.15% | 0.62% | 4.9% |
| 40 | 0.13 | 0.59 | 0.20% | 0.42% | 3.3% |
| 60 | 0.13 | 0.55 | 0.20% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.27 | 0.17 | 0.10 | 0.03 | 0.13 | 0.13 | 0.02 | 0.05 | 0.10 | 0.04 | 0.09 | 0.08 | 0.03 | -0.09 | -0.03 | -0.07 | -0.02 | -0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.60 | -2.44 | -0.60 | -2.44 | 1.77 | 1.40 |
| 2013 | 0.35 | 1.20 | -0.84 | 1.20 | -0.84 | 1.73 | 1.18 |
| 2014 | 0.38 | 1.09 | -0.97 | 1.09 | -0.97 | 1.75 | 1.15 |
| 2015 | 0.42 | 1.95 | 0.38 | 1.95 | 0.38 | 1.91 | 1.40 |
| 2016 | 0.31 | 1.05 | -0.80 | 1.05 | -0.80 | 0.60 | 0.08 |
| 2017 | 1.13 | 3.18 | 1.00 | 3.18 | 1.00 | 0.28 | -0.18 |
| 2018 | 0.67 | 2.42 | 0.81 | 2.42 | 0.81 | 0.35 | -0.10 |
| 2019 | 0.42 | 0.88 | -1.12 | 0.88 | -1.12 | -0.28 | -0.77 |
| 2020 | 0.23 | -0.81 | -1.75 | -0.81 | -1.75 | -2.56 | -2.97 |
| 2021 | 0.43 | 2.36 | 0.36 | 2.36 | 0.36 | 1.59 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 17% of the gross P&L (19% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.71% against 2.73%).
- Against the market: long side 2.38% a year (Sharpe 1.19), short side 0.34% (Sharpe 0.16; positive = its names lagged the market); long share 87%. Raw: long 3.73%, short -1.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 2.03% | 1.17 | 0.11 |
| mid | 4% | 0.10% | 0.07 | 0.12 |
| high | 22% | 0.59% | 0.47 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.190% | 7.0% | 64 |
| OMER@2009-10-08 | OMER | 0.169% | 6.2% | 133 |
| REVG@2017-01-27 | REVG | -0.144% | -5.3% | 27 |
| CLDR@2017-04-28 | CLDR | 0.128% | 4.7% | 35 |
| VSAT@2004-01-02 | VSAT | -0.127% | -4.7% | 159 |
| JWN@2004-01-02 | JWN | 0.121% | 4.5% | 90 |
| LE@2014-04-07 | LE | -0.121% | -4.4% | 62 |
| GES@2004-01-02 | GES | 0.116% | 4.2% | 91 |
| VRTU@2007-08-03 |  | 0.115% | 4.2% | 99 |
| ENTA@2013-03-21 | ENTA | 0.114% | 4.2% | 107 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.05759 | 21.4% | -1.2325% | -4.5% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.01676 | 72.0% | 1.2068% | 4.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02446 | 46.8% | -1.1453% | -4.2% |  |
| 2020-03-13 | BXC@2004-12-14 | BXC | -0.04537 | 22.9% | -1.0401% | -3.8% |  |
| 2020-06-09 | CLDR@2017-04-28 | CLDR | 0.04977 | 18.7% | 0.9304% | 3.4% |  |
| 2020-03-12 | COHU@2004-01-02 | COHU | 0.04520 | -16.5% | -0.7477% | -2.7% |  |
| 2015-06-10 | KMRT@2004-01-02 | SHLD | 0.03764 | -19.4% | -0.7289% | -2.7% |  |
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.04296 | 16.4% | -0.7054% | -2.6% |  |
| 2020-03-12 | CCRN@2004-01-02 | CCRN | 0.03758 | -18.0% | -0.6759% | -2.5% |  |
| 2020-03-11 | ASPS@2009-08-10 | ASPS | -0.05341 | -11.7% | 0.6269% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.30 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **82,532**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
