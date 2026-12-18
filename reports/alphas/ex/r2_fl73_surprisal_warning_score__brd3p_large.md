# r2_fl73_surprisal_warning_score__brd3p_large

FL73 breadth bucket: -1 for a firm with 3 or more distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN; the more liquid half only (ranks 1-1,000 by 63-session dollar volume through t-1; others neutral).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -165% / 42% / 10% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / 2.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.47 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.47 | 0.45 |
| residual Sharpe after momentum and reversal | 0.43 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.46 |
| rank IC x 100 | 0.04 | 0.29 |
| IC t-stat | 0.30 | 1.73 |
| P&L t-stat, gross, unsmoothed | 1.55 | 1.54 |
| Sharpe, gross, best-net half-life | 0.48 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.33 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.48 | **0.43** | 0.16 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.47 | 0.43 | 0.16 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.06 | 0.04 | -0.01 | -0.06 | 0.15 | 0.05 | 0.07 | 0.11 | -0.14 | -0.10 | -0.11 | -0.07 | 0.03 | 0.06 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.22 | 0.47 | 0.91% | 0.81% | 6.4% |
| 2 | 0.28 | 0.48 | 1.15% | 0.58% | 4.6% |
| 5 | 0.24 | 0.43 | 0.99% | 0.50% | 3.9% |
| 10 | 0.18 | 0.35 | 0.69% | 0.44% | 3.5% |
| 20 | 0.12 | 0.29 | 0.43% | 0.39% | 3.1% |
| 40 | 0.15 | 0.33 | 0.53% | 0.34% | 2.7% |
| 60 | 0.20 | 0.38 | 0.66% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.05 | 0.02 | 0.02 | 0.01 | -0.03 | -0.03 | -0.02 | 0.00 | -0.01 | 0.04 | 0.04 | 0.02 | 0.04 | 0.07 | 0.10 | 0.09 | 0.11 | 0.10 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | 0.50 | 0.21 | 0.55 | 0.19 | 0.50 | 0.21 |
| 2013 | -0.34 | -0.55 | -0.86 | -0.60 | -0.99 | -0.55 | -0.86 |
| 2014 | 0.50 | 0.69 | 0.46 | 0.68 | 0.40 | 0.69 | 0.46 |
| 2015 | 0.16 | 0.59 | 0.35 | 0.58 | 0.26 | 0.59 | 0.35 |
| 2016 | 0.07 | 0.13 | -0.11 | 0.15 | -0.15 | 0.13 | -0.11 |
| 2017 | 0.40 | 1.26 | 0.98 | 1.15 | 0.80 | 1.26 | 0.98 |
| 2018 | 0.18 | 1.16 | 0.94 | 1.12 | 0.84 | 1.16 | 0.94 |
| 2019 | 0.18 | -0.09 | -0.32 | 0.01 | -0.30 | -0.09 | -0.32 |
| 2020 | 0.65 | 1.47 | 1.32 | 1.60 | 1.41 | 1.47 | 1.32 |
| 2021 | -1.08 | -0.34 | -0.47 | -0.47 | -0.63 | -0.34 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.48

- Top 1% of name-days: -165% of the gross P&L (42% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.80% against 1.98%).
- Against the market: long side -0.35% a year (Sharpe -0.14), short side 2.23% (Sharpe 0.48; positive = its names lagged the market); long share -19%. Raw: long 7.51%, short -5.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.55 | 0.00 |
| mid | 44% | 0.88% | 0.32 | 0.32 |
| high | 57% | 1.12% | 0.33 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.375% | 18.9% | 1912 |
| NVCR@2015-10-02 | NVCR | -0.339% | -17.1% | 815 |
| SM@2004-01-02 | SM | 0.332% | 16.8% | 2297 |
| DOW@2004-01-02 | DD | 0.317% | 16.0% | 2517 |
| SOLR@2008-07-24 |  | 0.295% | 14.9% | 415 |
| FD@2004-01-02 | M | -0.278% | -14.0% | 2495 |
| MDP@2004-01-02 |  | 0.276% | 14.0% | 2051 |
| WFR@2004-01-02 | SUNE | -0.268% | -13.5% | 669 |
| MDV@2006-03-15 |  | -0.254% | -12.8% | 1196 |
| LTD@2004-01-02 |  | -0.251% | -12.7% | 2433 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.04104 | -52.9% | 2.1714% | 11.0% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02805 | 64.9% | -1.8196% | -9.2% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | -0.04085 | 37.3% | -1.5243% | -7.7% |  |
| 2020-03-19 | TRGP@2010-12-07 | TRGP | -0.04133 | 35.1% | -1.4504% | -7.3% |  |
| 2020-03-18 | TRGP@2010-12-07 | TRGP | -0.04167 | -34.4% | 1.4333% | 7.2% |  |
| 2021-04-13 | NVCR@2015-10-02 | NVCR | -0.02869 | 49.6% | -1.4240% | -7.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01258 | -92.8% | 1.1672% | 5.9% | yes |
| 2020-06-08 | CRON@2018-02-27 | CRON | -0.05320 | 21.5% | -1.1447% | -5.8% |  |
| 2020-03-17 | TRGP@2010-12-07 | TRGP | -0.04098 | -26.7% | 1.0922% | 5.5% |  |
| 2020-08-04 | IRTC@2016-10-20 | IRTC | -0.03133 | 32.6% | -1.0221% | -5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -156% of the gross P&L (40% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.80% against 1.97%).
- Against the market: long side -0.27% a year (Sharpe -0.10), short side 2.10% (Sharpe 0.45; positive = its names lagged the market); long share -15%. Raw: long 7.59%, short -5.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 34% | 0.68% | 0.25 | 0.32 |
| high | 66% | 1.29% | 0.38 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRGP@2010-12-07 | TRGP | 0.453% | 23.0% | 1912 |
| SM@2004-01-02 | SM | 0.358% | 18.2% | 2281 |
| NVCR@2015-10-02 | NVCR | -0.336% | -17.1% | 731 |
| SOLR@2008-07-24 |  | 0.289% | 14.7% | 390 |
| DOW@2004-01-02 | DD | 0.288% | 14.6% | 2517 |
| WFR@2004-01-02 | SUNE | -0.286% | -14.5% | 669 |
| FD@2004-01-02 | M | -0.278% | -14.1% | 2495 |
| LTD@2004-01-02 |  | -0.251% | -12.7% | 2433 |
| MDV@2006-03-15 |  | -0.250% | -12.7% | 1196 |
| BE@2018-07-25 | BE | -0.234% | -11.9% | 369 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.03813 | -52.9% | 2.0176% | 10.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02738 | 64.9% | -1.7760% | -9.0% |  |
| 2020-03-18 | TRGP@2010-12-07 | TRGP | -0.04246 | -34.4% | 1.4605% | 7.4% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | -0.03901 | 37.3% | -1.4555% | -7.4% |  |
| 2020-03-19 | TRGP@2010-12-07 | TRGP | -0.03930 | 35.1% | -1.3792% | -7.0% |  |
| 2021-04-13 | NVCR@2015-10-02 | NVCR | -0.02775 | 49.6% | -1.3771% | -7.0% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.02573 | 52.4% | -1.3478% | -6.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01247 | -92.8% | 1.1566% | 5.9% | yes |
| 2020-03-17 | TRGP@2010-12-07 | TRGP | -0.04239 | -26.7% | 1.1299% | 5.7% |  |
| 2020-06-08 | CRON@2018-02-27 | CRON | -0.05009 | 21.5% | -1.0778% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | -0.11 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **64,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
