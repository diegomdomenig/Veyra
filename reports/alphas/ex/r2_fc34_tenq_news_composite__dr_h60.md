# r2_fc34_tenq_news_composite__dr_h60

__dr (deferred revenue alone) at DECAY 60; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.77 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.86 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 15% / 30% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 1.37% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / -0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.75 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.53 | 0.47 |
| residual Sharpe after momentum and reversal | 0.77 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.77 |
| rank IC x 100 | 0.09 | 0.11 |
| IC t-stat | 2.06 | 2.36 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.57 |
| Sharpe, gross, best-net half-life | 0.82 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.82 | **0.77** | 0.06 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.53 | 0.54 | 0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.02 | 0.03 | 0.03 | -0.04 | 0.06 | 0.12 | -0.02 | 0.02 | 0.00 | -0.08 | -0.09 | -0.06 | -0.09 | 0.03 | 0.03 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.53 | -0.18% | 1.10% | 8.7% |
| 2 | 0.25 | 0.66 | 0.54% | 0.68% | 5.4% |
| 5 | 0.31 | 0.65 | 0.69% | 0.51% | 4.1% |
| 10 | 0.37 | 0.66 | 0.81% | 0.41% | 3.3% |
| 20 | 0.46 | 0.72 | 1.02% | 0.35% | 2.8% |
| 40 | 0.58 | 0.82 | 1.32% | 0.32% | 2.5% |
| 60 | 0.58 | 0.82 | 1.37% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.10 | 0.09 | 0.11 | 0.10 | 0.11 | 0.13 | 0.13 | 0.12 | 0.13 | 0.11 | 0.13 | 0.12 | 0.11 | 0.12 | 0.13 | 0.14 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.31 | 0.19 | -0.24 | -0.70 | 0.31 | 0.18 |
| 2013 | -0.11 | 0.18 | -0.09 | -0.62 | -1.36 | 0.36 | 0.11 |
| 2014 | 0.10 | 1.04 | 0.75 | -0.30 | -0.95 | 1.08 | 0.79 |
| 2015 | -0.05 | 0.65 | 0.39 | 1.22 | 0.56 | 0.55 | 0.30 |
| 2016 | 0.19 | 1.61 | 1.29 | 2.29 | 1.50 | 1.55 | 1.23 |
| 2017 | 0.02 | -0.03 | -0.35 | 0.41 | -0.41 | -0.07 | -0.37 |
| 2018 | 0.64 | 2.62 | 2.37 | 1.57 | 1.17 | 2.19 | 1.93 |
| 2019 | 0.24 | 1.55 | 1.22 | 0.94 | 0.25 | 1.54 | 1.22 |
| 2020 | 0.10 | 0.31 | 0.06 | 0.13 | -0.43 | 0.51 | 0.28 |
| 2021 | 0.16 | 1.86 | 1.55 | 1.45 | 0.67 | 1.74 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.82

- Top 1% of name-days: 43% of the gross P&L (15% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.91% against 1.87%).
- Against the market: long side 2.23% a year (Sharpe 0.80), short side -0.37% (Sharpe -0.14; positive = its names lagged the market); long share 120%. Raw: long 9.61%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.01 | 0.23 |
| mid | 66% | 1.24% | 0.80 | 0.28 |
| high | 33% | 0.61% | 0.35 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWX@2004-01-02 |  | 0.181% | 9.7% | 1578 |
| NIHD@2004-01-02 | NIHD | 0.157% | 8.4% | 363 |
| LPSN@2004-01-02 | LPSN | 0.134% | 7.2% | 1795 |
| ADBE@2004-01-02 | ADBE | 0.116% | 6.2% | 2301 |
| HPQ@2004-01-02 | HPQ | -0.110% | -5.9% | 2301 |
| GRMN@2004-01-02 | GRMN | -0.110% | -5.9% | 2295 |
| ATVI@2004-01-02 | ATVI | 0.107% | 5.7% | 2294 |
| ETSY@2015-04-16 | ETSY | -0.106% | -5.7% | 795 |
| CONN@2004-01-02 | CONN | 0.102% | 5.5% | 1349 |
| FIVN@2014-04-04 | FIVN | 0.098% | 5.2% | 1054 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01764 | -48.4% | 0.8544% | 4.6% |  |
| 2012-05-07 | CTSH@2004-01-02 | CTSH | -0.04268 | -19.2% | 0.8185% | 4.4% |  |
| 2012-08-07 | NIHD@2004-01-02 | NIHD | -0.02418 | -24.4% | 0.5895% | 3.2% |  |
| 2012-04-26 | CTXS@2004-01-02 | CTXS | 0.03915 | 12.4% | 0.4865% | 2.6% |  |
| 2012-08-06 | NIHD@2004-01-02 | NIHD | -0.02474 | 18.8% | -0.4656% | -2.5% |  |
| 2013-02-20 | GRMN@2004-01-02 | GRMN | 0.04931 | -9.4% | -0.4650% | -2.5% |  |
| 2012-04-24 | NFLX@2004-01-02 | NFLX | -0.03197 | -13.9% | 0.4445% | 2.4% |  |
| 2012-05-18 | ADSK@2004-01-02 | ADSK | 0.03263 | -12.9% | -0.4199% | -2.3% |  |
| 2012-05-23 | DELL@2004-01-02 | DELL | 0.02350 | -17.2% | -0.4037% | -2.2% |  |
| 2012-07-25 | JNPR@2004-01-02 | JNPR | 0.03478 | 11.4% | 0.3956% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 34% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.24% against 1.14%).
- Against the market: long side 1.15% a year (Sharpe 0.44), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 7.90%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.02% | -0.01 | 0.22 |
| mid | 71% | 0.81% | 0.56 | 0.27 |
| high | 30% | 0.35% | 0.22 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPSN@2004-01-02 | LPSN | 0.140% | 12.3% | 1518 |
| HPQ@2004-01-02 | HPQ | -0.117% | -10.3% | 1996 |
| CTSH@2004-01-02 | CTSH | 0.116% | 10.2% | 2026 |
| GRMN@2004-01-02 | GRMN | -0.115% | -10.1% | 2018 |
| NFLX@2004-01-02 | NFLX | 0.113% | 9.9% | 1816 |
| CMI@2004-01-02 | CMI | 0.112% | 9.8% | 2040 |
| SOLR@2008-07-24 |  | -0.110% | -9.7% | 120 |
| CELG@2004-01-02 |  | -0.108% | -9.5% | 1557 |
| LOW@2004-01-02 | LOW | -0.103% | -9.0% | 1868 |
| COHR@2004-01-02 | COHR | 0.098% | 8.6% | 1492 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.01587 | -48.4% | 0.7689% | 6.8% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.01309 | 47.5% | 0.6222% | 5.5% |  |
| 2012-05-07 | CTSH@2004-01-02 | CTSH | -0.03239 | -19.2% | 0.6212% | 5.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00565 | -92.8% | -0.5241% | -4.6% | yes |
| 2012-10-19 | MRVL@2004-01-02 | MRVL | 0.03364 | -14.3% | -0.4814% | -4.2% |  |
| 2012-08-30 | FSLR@2006-11-17 | FSLR | 0.02558 | -18.7% | -0.4786% | -4.2% |  |
| 2012-04-24 | NFLX@2004-01-02 | NFLX | -0.03233 | -13.9% | 0.4495% | 3.9% |  |
| 2013-01-14 | DELL@2004-01-02 | DELL | 0.03425 | 13.0% | 0.4438% | 3.9% |  |
| 2012-09-20 | NIHD@2004-01-02 | NIHD | -0.02373 | 17.5% | -0.4142% | -3.6% |  |
| 2012-06-11 | GRMN@2004-01-02 | GRMN | 0.04827 | -8.6% | -0.4131% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.17 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **83,785**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
