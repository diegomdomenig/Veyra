# r2_fc32_cash_confirmation__rev_fade_h5

__rev_fade (|r| c) held 5 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.52** |
| Sharpe, gross, unsmoothed | 1.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.47 / 1.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.60 / 1.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 22% / 21% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 3.64 |
| IC t-stat (Newey-West, 10 lags) | 6.43 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0209 / 7.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 41% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.52 | 1.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.52 | 1.30 |
| residual Sharpe after momentum and reversal | 1.47 | 1.34 |
| Sharpe, gross, returns clipped at ±30% | 1.60 | 1.39 |
| rank IC x 100 | 0.54 | 0.55 |
| IC t-stat | 6.43 | 6.41 |
| P&L t-stat, gross, unsmoothed | 4.92 | 4.12 |
| Sharpe, gross, best-net half-life | 0.59 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.52 | **1.47** | 0.08 | 0.01 | 0.02 |
| unsmoothed (h0) | 1.52 | 1.47 | 0.08 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.05 | 0.03 | -0.04 | -0.07 | 0.50 | -0.03 | 0.24 | 0.09 | -0.21 | -0.23 | -0.09 | -0.19 | 0.36 | 0.36 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 1.52 | 0.23% | 4.05% | 32.2% |
| 2 | -0.22 | 0.88 | -0.53% | 2.51% | 19.9% |
| 5 | -0.45 | 0.66 | -0.75% | 1.66% | 13.2% |
| 10 | -0.49 | 0.55 | -0.73% | 1.33% | 10.5% |
| 20 | 0.06 | 0.62 | 0.10% | 0.63% | 5.0% |
| 40 | 0.17 | 0.59 | 0.29% | 0.46% | 3.6% |
| 60 | 0.21 | 0.59 | 0.38% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.38 | 0.24 | 0.18 | 0.10 | 0.08 | 0.13 | 0.12 | 0.16 | 0.13 | 0.15 | 0.12 | 0.18 | 0.11 | 0.04 | 0.02 | 0.08 | 0.11 | 0.01 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 1.43 | -0.37 | 1.43 | -0.37 | 2.14 | 1.76 |
| 2013 | 0.47 | 1.45 | -1.29 | 1.45 | -1.29 | 0.37 | -0.17 |
| 2014 | 0.32 | 1.48 | -0.59 | 1.48 | -0.59 | 0.28 | -0.26 |
| 2015 | 0.85 | 3.73 | 2.05 | 3.73 | 2.05 | 2.47 | 2.04 |
| 2016 | 0.60 | 3.05 | 1.32 | 3.05 | 1.32 | -0.57 | -0.99 |
| 2017 | 1.40 | 3.87 | 1.90 | 3.87 | 1.90 | 1.10 | 0.76 |
| 2018 | 0.95 | 2.37 | 0.81 | 2.37 | 0.81 | 2.15 | 1.75 |
| 2019 | 0.27 | 0.66 | -1.29 | 0.66 | -1.29 | -1.16 | -1.58 |
| 2020 | 0.09 | 0.53 | -0.26 | 0.53 | -0.26 | -0.92 | -1.22 |
| 2021 | -0.08 | -0.01 | -1.36 | -0.01 | -1.36 | 0.88 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.52

- Top 1% of name-days: 37% of the gross P&L (22% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 1.60 (return a year 4.48% against 4.39%).
- Against the market: long side 2.91% a year (Sharpe 1.27), short side 1.47% (Sharpe 0.64; positive = its names lagged the market); long share 66%. Raw: long 3.39%, short 0.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 2.89% | 1.46 | 0.11 |
| mid | 22% | 0.98% | 0.55 | 0.13 |
| high | 12% | 0.51% | 0.35 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLXN@2014-02-12 |  | 0.253% | 5.8% | 52 |
| CMN@2004-01-02 |  | -0.224% | -5.1% | 73 |
| FRAN@2011-07-22 | FRAN | -0.189% | -4.3% | 58 |
| KMRT@2004-01-02 | SHLD | 0.177% | 4.0% | 35 |
| CMTL@2004-01-02 | CMTL | 0.165% | 3.8% | 106 |
| BNFT@2013-09-18 | BNFT | 0.157% | 3.6% | 113 |
| CTRN@2005-05-18 | CTRN | 0.144% | 3.3% | 77 |
| VUZI@2015-01-28 | VUZI | 0.139% | 3.2% | 17 |
| FLEX@2004-01-02 | FLEX | 0.139% | 3.2% | 107 |
| CRM@2004-06-23 | CRM | 0.139% | 3.2% | 97 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.07415 | -32.2% | 2.3905% | 5.5% |  |
| 2020-03-18 | FLXN@2014-02-12 | FLXN | -0.06234 | -21.8% | 1.3594% | 3.1% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.06539 | -19.2% | -1.2570% | -2.9% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.02138 | 58.4% | -1.2486% | -2.8% |  |
| 2020-03-13 | CCRN@2004-01-02 | CCRN | -0.05312 | 22.7% | -1.2062% | -2.8% |  |
| 2015-06-10 | KMRT@2004-01-02 | SHLD | -0.06103 | -19.4% | 1.1819% | 2.7% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.04446 | 23.6% | -1.0503% | -2.4% |  |
| 2020-03-16 | CMN@2004-01-02 | CMD | 0.04577 | -22.5% | -1.0292% | -2.3% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.03383 | 28.7% | 0.9704% | 2.2% |  |
| 2021-03-17 | VUZI@2015-01-28 | VUZI | 0.05783 | 16.0% | 0.9252% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.01 | 0.35 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **79,613**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
