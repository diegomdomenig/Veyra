# r2_al48_pat_grant_window_return__diff_rare13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 26 weeks; E_pat names with at most 13 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.39 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 86% / 12% / 25% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 13% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / -0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.54 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.49 | 0.52 |
| residual Sharpe after momentum and reversal | 0.55 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.45 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.47 | 0.91 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.65 |
| Sharpe, gross, best-net half-life | 0.50 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.19 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.50 | **0.55** | -0.07 | -0.00 | 0.02 |
| unsmoothed (h0) | 0.49 | 0.55 | -0.07 | -0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.04 | -0.03 | 0.02 | 0.02 | -0.01 | -0.13 | 0.03 | -0.05 | -0.02 | 0.04 | 0.07 | 0.02 | 0.01 | -0.02 | 0.02 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.49 | 0.05% | 0.96% | 7.6% |
| 2 | 0.13 | 0.50 | 0.33% | 0.69% | 5.5% |
| 5 | 0.08 | 0.40 | 0.20% | 0.57% | 4.5% |
| 10 | -0.00 | 0.28 | -0.01% | 0.49% | 3.9% |
| 20 | -0.14 | 0.13 | -0.35% | 0.44% | 3.5% |
| 40 | -0.22 | 0.04 | -0.56% | 0.40% | 3.2% |
| 60 | -0.23 | 0.02 | -0.59% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.03 | 0.02 | -0.01 | -0.02 | -0.04 | -0.05 | -0.05 | -0.06 | -0.07 | -0.07 | -0.08 | -0.07 | -0.04 | -0.04 | -0.04 | -0.02 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.29 | 0.90 | 1.20 | 0.70 | 1.29 | 0.90 |
| 2013 | 0.63 | 0.89 | 0.47 | 0.88 | 0.33 | 0.89 | 0.47 |
| 2014 | -0.08 | 1.48 | 1.07 | 1.58 | 1.05 | 1.48 | 1.07 |
| 2015 | -0.21 | -0.61 | -0.98 | -0.44 | -0.92 | -0.61 | -0.98 |
| 2016 | 0.10 | 1.48 | 1.07 | 1.36 | 0.85 | 1.48 | 1.07 |
| 2017 | -0.01 | -1.05 | -1.42 | -1.04 | -1.53 | -1.05 | -1.42 |
| 2018 | 0.15 | 0.77 | 0.42 | 0.50 | 0.05 | 0.77 | 0.42 |
| 2019 | 0.47 | 1.93 | 1.59 | 1.90 | 1.48 | 1.93 | 1.59 |
| 2020 | -0.44 | -0.05 | -0.38 | -0.06 | -0.48 | -0.05 | -0.38 |
| 2021 | -0.41 | -0.83 | -1.17 | -0.73 | -1.17 | -0.83 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.50

- Top 1% of name-days: 86% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.90% against 1.27%).
- Against the market: long side 1.51% a year (Sharpe 0.49), short side -0.21% (Sharpe -0.06; positive = its names lagged the market); long share 116%. Raw: long 9.35%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.72% | 0.39 | 0.36 |
| mid | 47% | 0.60% | 0.35 | 0.34 |
| high | -3% | -0.04% | -0.03 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.192% | 15.0% | 2068 |
| EXAS@2004-01-02 | EXAS | 0.152% | 11.9% | 2499 |
| MNK@2013-07-01 | MNK | -0.141% | -11.1% | 431 |
| AMRS@2010-09-28 | AMRS | 0.130% | 10.2% | 296 |
| TEX@2004-01-02 | TEX | -0.129% | -10.1% | 2517 |
| LPSN@2004-01-02 | LPSN | 0.117% | 9.2% | 1647 |
| OSTK@2004-01-02 | OSTK | -0.112% | -8.8% | 1822 |
| CPS@2013-10-17 | CPS | 0.112% | 8.8% | 1428 |
| PTLA@2013-05-22 |  | 0.111% | 8.7% | 1444 |
| AAOI@2013-09-26 | AAOI | -0.107% | -8.4% | 1443 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00407 | 230.9% | -0.9395% | -7.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00265 | 295.4% | 0.7836% | 6.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00534 | 130.4% | 0.6969% | 5.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00539 | 119.6% | -0.6444% | -5.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00322 | 199.7% | 0.6428% | 5.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00756 | 84.2% | 0.6365% | 5.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00470 | 120.1% | 0.5639% | 4.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00697 | 76.3% | 0.5324% | 4.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00389 | 130.0% | 0.5060% | 4.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00542 | -82.8% | 0.4490% | 3.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.87% against 1.27%).
- Against the market: long side 1.48% a year (Sharpe 0.48), short side -0.19% (Sharpe -0.06; positive = its names lagged the market); long share 115%. Raw: long 9.32%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.69% | 0.38 | 0.36 |
| mid | 49% | 0.62% | 0.37 | 0.34 |
| high | -4% | -0.05% | -0.04 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.201% | 15.8% | 2060 |
| EXAS@2004-01-02 | EXAS | 0.147% | 11.6% | 2495 |
| MNK@2013-07-01 | MNK | -0.147% | -11.6% | 431 |
| LPSN@2004-01-02 | LPSN | 0.132% | 10.4% | 1639 |
| AMRS@2010-09-28 | AMRS | 0.126% | 9.9% | 296 |
| CPS@2013-10-17 | CPS | 0.120% | 9.5% | 1428 |
| PRTA@2012-12-21 | PRTA | 0.114% | 9.0% | 1207 |
| TEX@2004-01-02 | TEX | -0.113% | -9.0% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.112% | 8.8% | 668 |
| OSTK@2004-01-02 | OSTK | -0.109% | -8.6% | 1818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00448 | 230.9% | -1.0345% | -8.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00297 | 295.4% | 0.8762% | 6.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00342 | 199.7% | 0.6830% | 5.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00522 | 130.4% | 0.6812% | 5.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00766 | 84.2% | 0.6454% | 5.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00476 | 119.6% | -0.5699% | -4.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00453 | 120.1% | 0.5435% | 4.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00685 | 76.3% | 0.5229% | 4.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00389 | 130.0% | 0.5053% | 4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00251 | 193.5% | 0.4856% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.16 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **46,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
