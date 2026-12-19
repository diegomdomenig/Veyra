# r2_an57_bk_skill_rc__d21

As main, DECAY over 21 sessions.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.50 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.60 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 36% / 16% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.89 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 8.6% |
| cost-model cost a year | 2.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.44% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.41 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.31 |
| residual Sharpe after momentum and reversal | 0.50 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.46 |
| rank IC x 100 | 0.04 | 0.07 |
| IC t-stat | 0.89 | 1.56 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.05 |
| Sharpe, gross, best-net half-life | 0.51 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.58 | **0.50** | 0.11 | 0.02 | 0.03 |
| unsmoothed (h0) | 0.49 | 0.49 | 0.10 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.08 | 0.07 | 0.02 | 0.00 | -0.09 | 0.20 | -0.07 | 0.07 | -0.02 | -0.09 | -0.09 | -0.11 | -0.04 | 0.03 | 0.09 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.49 | -1.71% | 3.21% | 25.5% |
| 2 | -0.24 | 0.49 | -0.75% | 2.05% | 16.2% |
| 5 | -0.04 | 0.58 | -0.12% | 1.49% | 11.8% |
| 10 | -0.03 | 0.51 | -0.07% | 1.08% | 8.6% |
| 20 | -0.09 | 0.38 | -0.19% | 0.76% | 6.0% |
| 40 | -0.14 | 0.28 | -0.26% | 0.55% | 4.4% |
| 60 | -0.17 | 0.23 | -0.30% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.08 | 0.04 | 0.08 | 0.08 | 0.14 | 0.09 | 0.10 | 0.11 | 0.08 | 0.10 | 0.09 | 0.10 | 0.10 | 0.07 | 0.07 | 0.09 | 0.04 | 0.04 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.29 | 0.69 | 1.72 | 0.82 | 1.02 | 0.50 |
| 2013 | 0.36 | 2.21 | 1.46 | 3.09 | 1.87 | 1.84 | 1.19 |
| 2014 | 0.05 | 1.07 | 0.33 | 1.13 | -0.03 | 1.46 | 0.82 |
| 2015 | 0.10 | 1.34 | 0.71 | 2.05 | 1.03 | 1.20 | 0.64 |
| 2016 | 0.01 | -0.41 | -1.11 | -0.46 | -1.62 | -0.27 | -0.87 |
| 2017 | 0.11 | 0.98 | 0.31 | 0.17 | -0.92 | 1.18 | 0.59 |
| 2018 | 0.07 | -0.21 | -0.86 | -1.68 | -2.69 | -0.17 | -0.72 |
| 2019 | -0.20 | -0.16 | -0.77 | 0.05 | -0.90 | -0.11 | -0.64 |
| 2020 | -0.03 | -0.37 | -0.85 | -0.13 | -0.87 | -0.79 | -1.22 |
| 2021 | 0.04 | 0.62 | 0.08 | -0.28 | -1.07 | 0.55 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.58

- Top 1% of name-days: 54% of the gross P&L (36% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.63% against 1.62%).
- Against the market: long side 1.06% a year (Sharpe 0.48), short side 0.56% (Sharpe 0.24; positive = its names lagged the market); long share 65%. Raw: long 8.94%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.28% | 0.20 | 0.16 |
| mid | 61% | 0.98% | 0.55 | 0.31 |
| high | 22% | 0.36% | 0.18 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOLD@2007-05-31 | FOLD | 0.190% | 11.7% | 1565 |
| APA@2004-01-02 | APA | -0.164% | -10.1% | 2206 |
| XEC@2004-01-02 |  | 0.152% | 9.4% | 2443 |
| DK@2006-05-04 | DK | -0.126% | -7.8% | 2233 |
| SPWRA@2008-09-30 | SPWR | 0.121% | 7.4% | 2090 |
| GEOY@2006-09-14 |  | -0.117% | -7.2% | 283 |
| JWN@2004-01-02 | JWN | 0.115% | 7.1% | 2109 |
| BOLD@2016-07-20 |  | 0.110% | 6.8% | 373 |
| ICPT@2012-10-11 | ICPT | -0.109% | -6.7% | 1668 |
| TGI@2004-01-02 | TGI | 0.093% | 5.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01596 | -53.5% | 0.8546% | 5.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00740 | 106.0% | 0.7843% | 4.8% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01229 | 62.4% | 0.7665% | 4.7% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01372 | 54.5% | -0.7473% | -4.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00828 | 87.0% | -0.7204% | -4.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00785 | 70.0% | 0.5496% | 3.4% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | -0.01245 | 41.6% | -0.5177% | -3.2% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01162 | -44.4% | 0.5163% | 3.2% |  |
| 2020-03-13 | PBF@2012-12-13 | PBF | -0.01059 | 48.3% | -0.5113% | -3.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00770 | -66.0% | 0.5078% | 3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -4% of the gross P&L (14% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 2.01% against 1.75%).
- Against the market: long side 1.98% a year (Sharpe 0.72), short side -0.21% (Sharpe -0.07; positive = its names lagged the market); long share 112%. Raw: long 9.86%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.32% | 0.18 | 0.16 |
| mid | 17% | 0.29% | 0.12 | 0.31 |
| high | 65% | 1.14% | 0.45 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOLD@2007-05-31 | FOLD | 0.209% | 11.9% | 154 |
| MMR@2004-01-02 | MMR | -0.157% | -9.0% | 42 |
| APA@2004-01-02 | APA | -0.153% | -8.7% | 551 |
| GME@2004-01-02 | GME | -0.152% | -8.7% | 282 |
| JWN@2004-01-02 | JWN | 0.147% | 8.4% | 542 |
| GEOY@2006-09-14 | GEOY | -0.142% | -8.1% | 79 |
| AVII@2004-01-02 | SRPT | 0.132% | 7.5% | 514 |
| BOLD@2016-07-20 | BOLD | 0.132% | 7.5% | 97 |
| WDC@2004-01-02 | WDC | -0.129% | -7.4% | 685 |
| OXY@2004-01-02 | OXY | -0.128% | -7.3% | 753 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01689 | 87.0% | -1.4690% | -8.4% |  |
| 2018-06-19 | PTCT@2013-06-20 | PTCT | 0.03255 | -30.6% | -0.9954% | -5.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00733 | 134.8% | -0.9881% | -5.6% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | -0.01804 | -53.5% | 0.9657% | 5.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00843 | 106.0% | 0.8935% | 5.1% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01610 | 54.5% | -0.8770% | -5.0% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01393 | -54.2% | 0.7543% | 4.3% |  |
| 2012-06-29 | VCLK@2004-01-02 | VCLK | 0.04530 | 16.2% | 0.7358% | 4.2% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.02038 | -36.0% | -0.7332% | -4.2% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.01051 | -66.0% | 0.6934% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.03 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **93,557**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
