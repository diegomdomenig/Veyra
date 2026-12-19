# r2_fc34_tenq_news_composite__dr

Component alone: +SUR(deferred_rev_cur / revenue_ttm) clipped +-3 (ASC 606 guard), residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.69 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 15% / 19% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -1.51 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0039 / -1.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.00% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.29% / -0.75% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.24 |
| residual Sharpe after momentum and reversal | 0.61 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.55 |
| rank IC x 100 | -0.09 | -0.10 |
| IC t-stat | -1.51 | -1.62 |
| P&L t-stat, gross, unsmoothed | -0.38 | -0.77 |
| Sharpe, gross, best-net half-life | 0.68 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.61** | 0.07 | 0.02 | 0.02 |
| unsmoothed (h0) | -0.12 | -0.16 | 0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | 0.02 | 0.02 | -0.02 | 0.09 | 0.12 | -0.03 | 0.02 | 0.02 | -0.09 | -0.09 | -0.04 | -0.12 | 0.00 | 0.04 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.12 | -2.22% | 1.84% | 14.6% |
| 2 | -0.88 | -0.22 | -1.83% | 1.25% | 9.9% |
| 5 | -0.61 | 0.01 | -1.15% | 1.01% | 8.0% |
| 10 | -0.09 | 0.42 | -0.18% | 0.82% | 6.5% |
| 20 | 0.30 | 0.60 | 0.62% | 0.40% | 3.1% |
| 40 | 0.38 | 0.63 | 0.82% | 0.34% | 2.7% |
| 60 | 0.44 | 0.68 | 1.00% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.07 | -0.09 | -0.08 | -0.06 | -0.01 | 0.00 | 0.01 | 0.03 | 0.04 | 0.01 | -0.00 | -0.03 | -0.03 | -0.03 | 0.03 | 0.05 | 0.10 | 0.14 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.63 | 0.52 | -0.17 | -0.46 | 0.63 | 0.52 |
| 2013 | -0.09 | -0.69 | -0.92 | -0.52 | -1.46 | -0.69 | -0.92 |
| 2014 | -0.17 | 0.32 | 0.02 | -1.07 | -2.29 | 0.32 | 0.02 |
| 2015 | -0.09 | 0.09 | -0.16 | 1.68 | 0.39 | 0.09 | -0.16 |
| 2016 | 0.14 | 0.50 | 0.18 | 1.71 | 0.65 | 0.50 | 0.18 |
| 2017 | -0.31 | -0.22 | -0.51 | -1.62 | -2.89 | -0.22 | -0.51 |
| 2018 | -0.16 | 2.96 | 2.73 | -1.55 | -1.98 | 2.96 | 2.73 |
| 2019 | 0.11 | 1.57 | 1.27 | -1.17 | -2.28 | 1.57 | 1.27 |
| 2020 | -0.02 | 0.61 | 0.40 | 0.32 | -0.35 | 0.61 | 0.40 |
| 2021 | -0.19 | 1.96 | 1.67 | -0.37 | -1.35 | 1.96 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: 51% of the gross P&L (15% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.50% against 1.54%).
- Against the market: long side 2.29% a year (Sharpe 0.79), short side -0.75% (Sharpe -0.30; positive = its names lagged the market); long share 149%. Raw: long 9.82%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.11% | 0.07 | 0.24 |
| mid | 76% | 1.17% | 0.71 | 0.29 |
| high | 17% | 0.26% | 0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPSN@2004-01-02 | LPSN | 0.184% | 12.0% | 1807 |
| ETSY@2015-04-16 | ETSY | -0.124% | -8.0% | 807 |
| FIVN@2014-04-04 | FIVN | 0.123% | 8.0% | 1066 |
| ALGN@2004-01-02 | ALGN | 0.120% | 7.8% | 2071 |
| PCS@2007-04-19 | TMUS | -0.115% | -7.4% | 2076 |
| ATVI@2004-01-02 | ATVI | 0.113% | 7.3% | 2208 |
| TMO@2004-01-02 | TMO | -0.112% | -7.3% | 2207 |
| ADP@2004-01-02 | ADP | -0.112% | -7.3% | 2146 |
| CTXS@2004-01-02 | CTXS | 0.110% | 7.2% | 2202 |
| NIHD@2004-01-02 | NIHD | 0.109% | 7.1% | 265 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-30 | FSLR@2006-11-17 | FSLR | 0.03878 | -18.7% | -0.7256% | -4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00268 | 230.9% | 0.6184% | 4.0% |  |
| 2013-02-20 | GRMN@2004-01-02 | GRMN | 0.05525 | -9.4% | -0.5209% | -3.4% |  |
| 2013-02-08 | ATVI@2004-01-02 | ATVI | 0.04468 | 11.2% | 0.5002% | 3.3% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00726 | 61.9% | -0.4493% | -2.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00626 | 68.6% | 0.4293% | 2.8% |  |
| 2013-01-09 | GRMN@2004-01-02 | GRMN | 0.06029 | -7.0% | -0.4210% | -2.7% |  |
| 2012-10-05 | FSLR@2006-11-17 | FSLR | 0.03772 | -11.0% | -0.4149% | -2.7% |  |
| 2012-10-24 | JNPR@2004-01-02 | JNPR | 0.04595 | -9.0% | -0.4132% | -2.7% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00686 | 59.9% | 0.4107% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: -103% of the gross P&L (16% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.26% against -0.26%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side -0.29% (Sharpe -0.12; positive = its names lagged the market); long share -13%. Raw: long 3.00%, short -3.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.13% | -0.09 | 0.13 |
| mid | -33% | 0.08% | 0.06 | 0.15 |
| high | 82% | -0.21% | -0.13 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUO@2018-04-12 | ZUO | 0.111% | -43.2% | 60 |
| JWN@2004-01-02 | JWN | -0.093% | 36.4% | 87 |
| SPLK@2012-04-19 | SPLK | 0.091% | -35.6% | 178 |
| GHQ@2008-03-20 | IRDM | -0.091% | 35.5% | 531 |
| OTEX@2004-01-02 | OTEX | -0.090% | 35.3% | 613 |
| OXM@2004-01-02 | OXM | -0.090% | 35.1% | 80 |
| SPWH@2014-04-17 | SPWH | -0.090% | 34.9% | 101 |
| AMAT@2004-01-02 | AMAT | 0.089% | -34.9% | 406 |
| VEEV@2013-10-16 | VEEV | -0.082% | 31.9% | 157 |
| NVDA@2004-01-02 | NVDA | 0.081% | -31.7% | 288 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-22 | SPWH@2014-04-17 | SPWH | -0.02443 | 39.6% | -0.9675% | 37.8% |  |
| 2020-06-24 | VVI@2004-01-02 | VVI | -0.06338 | -14.1% | 0.8968% | -35.0% |  |
| 2013-04-30 | OIS@2004-01-02 | OIS | -0.05106 | 16.7% | -0.8552% | 33.4% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.01705 | 47.5% | 0.8104% | -31.7% |  |
| 2021-04-01 | SLTD@2015-03-04 | SUNW | 0.04791 | 15.8% | 0.7572% | -29.6% |  |
| 2021-04-14 | APPY@2007-08-28 | RIOT | -0.04466 | -15.4% | 0.6857% | -26.8% |  |
| 2021-04-13 | APPY@2007-08-28 | RIOT | -0.04269 | 15.0% | -0.6404% | 25.0% |  |
| 2021-03-31 | SLTD@2015-03-04 | SUNW | 0.04470 | 13.4% | 0.6010% | -23.5% |  |
| 2021-04-05 | SLTD@2015-03-04 | SUNW | 0.04836 | -12.1% | -0.5832% | 22.8% |  |
| 2021-04-07 | APPY@2007-08-28 | RIOT | -0.05101 | -10.6% | 0.5403% | -21.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.08 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **83,064**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
