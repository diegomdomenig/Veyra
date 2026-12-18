# r2_fs29_cover_vs_bs_gap__rate

-X per 91 days of gap between the balance-sheet and cover dates (a rate), held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.38 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 171% / 15% / 21% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.66 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / -0.90% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.21 |
| residual Sharpe after momentum and reversal | 0.45 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.38 |
| rank IC x 100 | -0.04 | 0.03 |
| IC t-stat | -0.61 | 0.33 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.62 |
| Sharpe, gross, best-net half-life | 0.06 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.16 |
| best-net half-life | 20 | 40 |
| style R² | 0.49 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.45** | -0.22 | 0.01 | 0.18 |
| unsmoothed (h0) | 0.27 | 0.45 | -0.22 | 0.01 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.35 | 0.04 | 0.02 | -0.16 | -0.51 | 0.01 | -0.41 | 0.06 | 0.35 | 0.39 | 0.43 | 0.37 | -0.35 | 0.49 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.27 | -1.54% | 1.93% | 15.3% |
| 2 | -0.53 | 0.14 | -1.17% | 1.23% | 9.8% |
| 5 | -0.39 | 0.12 | -0.81% | 0.82% | 6.5% |
| 10 | -0.30 | 0.10 | -0.63% | 0.57% | 4.6% |
| 20 | -0.26 | 0.06 | -0.56% | 0.44% | 3.5% |
| 40 | -0.27 | 0.00 | -0.61% | 0.37% | 2.9% |
| 60 | -0.30 | -0.05 | -0.70% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.05 | -0.06 | -0.09 | -0.09 | -0.07 | -0.07 | -0.07 | -0.06 | -0.04 | -0.06 | -0.03 | -0.02 | -0.04 | -0.02 | -0.02 | -0.04 | -0.03 | -0.02 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.55 | -0.58 | 0.55 | -0.58 | 0.40 | -0.02 |
| 2013 | -0.05 | 0.13 | -0.99 | 0.13 | -0.99 | 0.03 | -0.46 |
| 2014 | -0.11 | -0.73 | -1.80 | -0.73 | -1.80 | -0.09 | -0.46 |
| 2015 | -0.29 | 0.48 | -0.32 | 0.48 | -0.32 | -0.71 | -1.02 |
| 2016 | 0.20 | 1.24 | 0.26 | 1.24 | 0.26 | 1.73 | 1.39 |
| 2017 | -0.15 | -0.37 | -1.59 | -0.37 | -1.59 | -1.08 | -1.48 |
| 2018 | 0.12 | 0.37 | -0.65 | 0.37 | -0.65 | -0.00 | -0.36 |
| 2019 | -0.08 | 0.06 | -0.84 | 0.06 | -0.84 | 0.09 | -0.22 |
| 2020 | -0.34 | -0.57 | -1.31 | -0.57 | -1.31 | -1.10 | -1.34 |
| 2021 | 0.38 | 1.37 | 0.62 | 1.37 | 0.62 | 1.59 | 1.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: 171% of the gross P&L (15% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.88% against 0.64%).
- Against the market: long side 1.34% a year (Sharpe 0.79), short side -0.71% (Sharpe -0.34; positive = its names lagged the market); long share 213%. Raw: long 9.20%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.54% | 0.40 | 0.33 |
| mid | -34% | -0.22% | -0.14 | 0.34 |
| high | 50% | 0.32% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.125% | -19.7% | 1493 |
| BLI@2004-01-02 | BIG | -0.117% | -18.3% | 1680 |
| LE@2014-04-07 | LE | 0.103% | 16.2% | 1055 |
| LAKE@2004-01-02 | LAKE | 0.096% | 15.1% | 258 |
| PLCE@2004-01-02 | PLCE | 0.093% | 14.5% | 1649 |
| AVAV@2007-01-23 | AVAV | 0.084% | 13.1% | 1664 |
| FLEX@2004-01-02 | FLEX | 0.083% | 13.0% | 1677 |
| MU@2004-01-02 | MU | -0.082% | -12.9% | 1676 |
| DBRN@2004-01-02 | ASNA | 0.080% | 12.6% | 854 |
| CVM@2004-01-02 | CVM | -0.080% | -12.5% | 205 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01216 | 72.5% | -0.8821% | -13.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00537 | 134.8% | -0.7241% | -11.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00335 | 199.7% | 0.6699% | 10.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00203 | 281.1% | -0.5694% | -8.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01274 | 42.6% | -0.5426% | -8.5% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.01791 | -30.2% | 0.5406% | 8.5% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01042 | 45.4% | -0.4727% | -7.4% |  |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.00825 | 57.2% | 0.4720% | 7.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00394 | 114.4% | -0.4505% | -7.1% |  |
| 2013-01-31 | LQDT@2006-02-23 | LQDT | -0.01949 | -22.4% | 0.4365% | 6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.12 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **9,872**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
