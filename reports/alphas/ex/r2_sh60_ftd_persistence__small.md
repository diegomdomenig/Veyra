# r2_sh60_ftd_persistence__small

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; traded in the less liquid half only (63-session dollar volume through t-1; catalogue: stronger in half S).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.88 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.81 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 15% / -5% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 72% |
| event IC (scored names only), mean / t-stat | -0.0095 / -4.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 1.46% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 0.86% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.58 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.64 | 0.48 |
| residual Sharpe after momentum and reversal | 0.88 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.64 |
| rank IC x 100 | 0.05 | 0.17 |
| IC t-stat | 0.45 | 1.33 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.34 |
| Sharpe, gross, best-net half-life | 0.81 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.81 | **0.88** | -0.08 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.64 | 0.65 | -0.05 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.01 | -0.37 | -0.06 | 0.18 | -0.55 | -0.12 | -0.02 | -0.05 | 0.10 | 0.13 | 0.18 | 0.28 | 0.11 | -0.23 | 0.45 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.64 | 0.33% | 0.84% | 6.7% |
| 2 | 0.19 | 0.62 | 0.43% | 0.70% | 5.5% |
| 5 | 0.26 | 0.65 | 0.59% | 0.61% | 4.8% |
| 10 | 0.35 | 0.69 | 0.81% | 0.54% | 4.3% |
| 20 | 0.47 | 0.78 | 1.14% | 0.48% | 3.8% |
| 40 | 0.55 | 0.81 | 1.38% | 0.42% | 3.3% |
| 60 | 0.56 | 0.81 | 1.46% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.06 | 0.08 | 0.08 | 0.10 | 0.11 | 0.10 | 0.08 | 0.06 | 0.07 | 0.06 | 0.09 | 0.08 | 0.09 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.84 | 2.54 | 3.31 | 2.74 | 2.74 | 2.45 |
| 2013 | 0.10 | 0.28 | -0.06 | -0.35 | -0.98 | 0.27 | -0.04 |
| 2014 | -0.16 | 1.83 | 1.53 | 2.05 | 1.49 | 1.87 | 1.58 |
| 2015 | 0.10 | 1.18 | 0.88 | 0.58 | 0.05 | 1.26 | 0.97 |
| 2016 | 0.98 | 3.21 | 2.93 | 2.29 | 1.77 | 3.23 | 2.96 |
| 2017 | -0.26 | -0.10 | -0.38 | 0.05 | -0.44 | -0.11 | -0.37 |
| 2018 | 0.01 | 0.37 | 0.07 | 0.49 | -0.04 | 0.43 | 0.14 |
| 2019 | -0.19 | 1.17 | 0.85 | 0.85 | 0.30 | 1.00 | 0.70 |
| 2020 | -0.64 | -1.94 | -2.15 | -2.31 | -2.69 | -1.91 | -2.11 |
| 2021 | 0.24 | 1.23 | 1.02 | 1.30 | 0.87 | 1.30 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.81

- Top 1% of name-days: -26% of the gross P&L (15% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.97% against 2.05%).
- Against the market: long side 1.21% a year (Sharpe 0.53), short side 0.85% (Sharpe 0.35; positive = its names lagged the market); long share 59%. Raw: long 9.07%, short -7.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | 3.06% | 1.02 | 0.64 |
| mid | -49% | -1.01% | -0.43 | 0.35 |
| high | 0% | 0.00% | 0.02 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.097% | 4.7% | 1910 |
| OSTK@2004-01-02 | OSTK | -0.069% | -3.4% | 1885 |
| PTC@2004-01-02 | PAR | -0.068% | -3.3% | 441 |
| ITCI@2014-01-31 | ITCI | -0.065% | -3.1% | 1594 |
| STRP@2013-08-01 |  | -0.064% | -3.1% | 564 |
| ESPR@2013-06-26 | ESPR | 0.061% | 3.0% | 1761 |
| RUBI@2014-04-02 | MGNI | -0.061% | -3.0% | 942 |
| MGNX@2013-10-10 | MGNX | 0.060% | 2.9% | 1741 |
| ZGNX@2010-11-23 | ZGNX | 0.059% | 2.9% | 1573 |
| SEDG@2015-03-26 | SEDG | -0.057% | -2.8% | 1424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00288 | 171.6% | -0.4940% | -2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00163 | 281.1% | 0.4594% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00227 | 193.5% | -0.4393% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00178 | 230.9% | 0.4114% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00214 | 168.1% | -0.3597% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00175 | 172.2% | 0.3018% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00267 | 112.4% | -0.3002% | -1.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00308 | -87.3% | 0.2689% | 1.3% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00196 | 130.4% | 0.2550% | 1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00168 | 151.2% | -0.2547% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: -59% of the gross P&L (12% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.44% against 1.41%).
- Against the market: long side 0.76% a year (Sharpe 0.32), short side 0.65% (Sharpe 0.27; positive = its names lagged the market); long share 54%. Raw: long 8.63%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 177% | 2.50% | 0.98 | 0.65 |
| mid | -78% | -1.10% | -0.55 | 0.35 |
| high | 1% | 0.02% | 0.40 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GHQ@2008-03-20 | IRDM | -0.082% | -5.8% | 2458 |
| ITCI@2014-01-31 | ITCI | -0.081% | -5.7% | 1410 |
| LXU@2004-01-02 | LXU | -0.070% | -4.9% | 1592 |
| MXWL@2004-01-02 | MXWL | 0.069% | 4.8% | 811 |
| CEVA@2004-01-02 | CEVA | 0.065% | 4.6% | 2517 |
| STRP@2013-08-01 |  | -0.064% | -4.5% | 495 |
| SNTA@2007-02-06 | MDGL | -0.063% | -4.5% | 1129 |
| WGO@2004-01-02 | WGO | -0.058% | -4.1% | 1584 |
| SPWRA@2008-09-30 | SPWR | -0.053% | -3.8% | 819 |
| PTC@2004-01-02 | PAR | -0.052% | -3.6% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00315 | 193.5% | -0.6091% | -4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00229 | 171.6% | -0.3923% | -2.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00133 | 281.1% | 0.3752% | 2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00149 | 230.9% | 0.3450% | 2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00171 | 172.2% | -0.2953% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00196 | 146.0% | 0.2869% | 2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00181 | 151.2% | -0.2740% | -1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00148 | 168.1% | -0.2482% | -1.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00219 | 110.5% | -0.2420% | -1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00185 | 130.0% | -0.2399% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.18 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **72,186**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
