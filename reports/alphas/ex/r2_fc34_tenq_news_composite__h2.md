# r2_fc34_tenq_news_composite__h2

The main at DECAY 2 (plateau of the short holds); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.72** |
| Sharpe, gross, unsmoothed | 1.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.75 / 1.75 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.77 / 1.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 3.86 |
| IC t-stat (Newey-West, 10 lags) | 5.36 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0240 / 6.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / -0.24% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.72 | 1.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.72 | 1.65 |
| residual Sharpe after momentum and reversal | 1.75 | 1.67 |
| Sharpe, gross, returns clipped at ±30% | 1.77 | 1.70 |
| rank IC x 100 | 0.54 | 0.56 |
| IC t-stat | 5.36 | 5.73 |
| P&L t-stat, gross, unsmoothed | 5.00 | 4.74 |
| Sharpe, gross, best-net half-life | 0.58 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.72 | **1.75** | -0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.72 | 1.75 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.09 | 0.01 | 0.01 | -0.01 | -0.03 | 0.07 | -0.20 | 0.02 | 0.08 | 0.02 | 0.07 | 0.07 | 0.06 | 0.07 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 1.72 | -0.71% | 3.54% | 28.1% |
| 2 | -0.16 | 1.25 | -0.22% | 1.91% | 15.1% |
| 5 | -0.38 | 0.87 | -0.50% | 1.58% | 12.6% |
| 10 | -0.36 | 0.79 | -0.50% | 1.50% | 11.9% |
| 20 | -0.31 | 0.61 | -0.50% | 1.29% | 10.2% |
| 40 | 0.20 | 0.57 | 0.35% | 0.42% | 3.3% |
| 60 | 0.23 | 0.58 | 0.43% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.33 | 0.24 | 0.05 | 0.02 | 0.11 | 0.02 | 0.07 | 0.12 | 0.14 | 0.08 | -0.00 | -0.07 | -0.08 | 0.04 | 0.06 | -0.00 | -0.02 | -0.06 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.78 | -1.28 | 0.78 | -1.28 | 1.83 | 1.54 |
| 2013 | 0.29 | 1.07 | -1.11 | 1.07 | -1.11 | 1.62 | 1.14 |
| 2014 | 0.24 | 1.08 | -1.52 | 1.08 | -1.52 | 1.37 | 0.87 |
| 2015 | 0.66 | 2.31 | -0.18 | 2.31 | -0.18 | 1.64 | 1.24 |
| 2016 | 0.50 | 1.53 | -0.57 | 1.53 | -0.57 | 0.28 | -0.14 |
| 2017 | 1.53 | 3.74 | 1.84 | 3.74 | 1.84 | -0.04 | -0.40 |
| 2018 | 0.74 | 1.89 | -0.05 | 1.89 | -0.05 | 1.23 | 0.86 |
| 2019 | 0.24 | 1.80 | -0.27 | 1.80 | -0.27 | -0.47 | -0.85 |
| 2020 | 0.68 | 1.93 | -0.22 | 1.93 | -0.22 | -2.32 | -2.64 |
| 2021 | 0.28 | 0.72 | -1.42 | 0.72 | -1.42 | 1.49 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.72

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.77 (return a year 2.94% against 2.88%).
- Against the market: long side 1.80% a year (Sharpe 1.32), short side 1.10% (Sharpe 0.81; positive = its names lagged the market); long share 62%. Raw: long 2.29%, short 0.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.21% | 1.02 | 0.06 |
| mid | 40% | 1.16% | 1.09 | 0.07 |
| high | 18% | 0.51% | 0.55 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRAY@2004-01-02 | CRAY | 0.115% | 4.0% | 44 |
| VNDA@2006-04-12 | VNDA | -0.114% | -4.0% | 64 |
| VSAT@2004-01-02 | VSAT | -0.080% | -2.8% | 45 |
| LRCX@2004-01-02 | LRCX | 0.076% | 2.6% | 34 |
| ACXM@2004-01-02 | RAMP | -0.069% | -2.4% | 55 |
| ENTA@2013-03-21 | ENTA | 0.066% | 2.3% | 37 |
| MXL@2010-03-24 | MXL | 0.064% | 2.2% | 46 |
| ASPS@2009-08-10 | ASPS | 0.063% | 2.2% | 52 |
| CSRA@2015-11-30 | CSRA | 0.063% | 2.2% | 2 |
| TRTN@2016-07-13 | TRTN | 0.061% | 2.1% | 16 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00953 | 95.9% | -0.9147% | -3.2% |  |
| 2016-02-16 | VSAT@2004-01-02 | VSAT | -0.06888 | 11.8% | -0.8118% | -2.8% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | 0.02039 | 31.1% | 0.6331% | 2.2% |  |
| 2020-04-30 | LRCX@2004-01-02 | LRCX | -0.06368 | -8.8% | 0.5620% | 2.0% |  |
| 2016-02-10 | RDEN@2004-01-02 | RDEN | 0.04516 | 12.1% | 0.5456% | 1.9% |  |
| 2015-10-26 | ATHN@2007-09-20 | ATHN | -0.05812 | -8.3% | 0.4849% | 1.7% |  |
| 2012-10-31 | RVBD@2006-09-21 | RVBD | 0.02572 | -18.3% | -0.4719% | -1.6% |  |
| 2019-10-28 | ASPS@2009-08-10 | ASPS | -0.05930 | -7.5% | 0.4433% | 1.5% |  |
| 2016-02-09 | RDEN@2004-01-02 | RDEN | 0.04395 | -9.9% | -0.4343% | -1.5% |  |
| 2016-02-16 | CRAY@2004-01-02 | CRAY | 0.02087 | 19.7% | 0.4101% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.42 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **83,295**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
