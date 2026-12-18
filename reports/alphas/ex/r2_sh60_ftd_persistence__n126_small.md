# r2_sh60_ftd_persistence__n126_small

SH60: persistent fails to deliver (shares can't be found) precede low returns; raw = -[fd_W(c) + 0.5 * 1(fend >= c)], fs = SEC fails balance / shares outstanding, fd_W(c) = share of the W latest visible settlement dates (files known by t) with fs >= c, fend = fs on the newest visible date; W = 42 dates, c = 0.05% of shares unless stated; W = 126 dates, the less liquid half only (gated).

Family SH, catalogue idea SH60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.96 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.84 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | -0.0030 / -2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.57 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.80 | 0.55 |
| residual Sharpe after momentum and reversal | 0.96 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.63 |
| rank IC x 100 | 0.20 | 0.32 |
| IC t-stat | 2.17 | 3.06 |
| P&L t-stat, gross, unsmoothed | 2.36 | 1.59 |
| Sharpe, gross, best-net half-life | 0.84 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.40 |
| best-net half-life | 20 | 40 |
| style R² | 0.49 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.84 | **0.96** | -0.08 | -0.04 | 0.03 |
| unsmoothed (h0) | 0.80 | 0.86 | -0.08 | 0.00 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | -0.01 | -0.40 | -0.05 | 0.16 | -0.57 | -0.14 | 0.04 | -0.08 | 0.12 | 0.16 | 0.18 | 0.31 | 0.15 | -0.27 | 0.49 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 0.80 | 0.89% | 0.61% | 4.9% |
| 2 | 0.46 | 0.80 | 1.00% | 0.48% | 3.8% |
| 5 | 0.50 | 0.81 | 1.09% | 0.43% | 3.4% |
| 10 | 0.53 | 0.83 | 1.17% | 0.39% | 3.1% |
| 20 | 0.56 | 0.84 | 1.23% | 0.36% | 2.8% |
| 40 | 0.56 | 0.82 | 1.25% | 0.34% | 2.7% |
| 60 | 0.54 | 0.80 | 1.25% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.21 | 0.21 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 2.20 | 1.86 | 2.39 | 1.87 | 2.20 | 1.86 |
| 2013 | 0.28 | 0.65 | 0.30 | 0.42 | -0.13 | 0.65 | 0.30 |
| 2014 | 0.02 | 1.45 | 1.12 | 1.83 | 1.35 | 1.45 | 1.12 |
| 2015 | 0.29 | 1.62 | 1.32 | 0.86 | 0.45 | 1.62 | 1.32 |
| 2016 | 0.85 | 3.21 | 2.92 | 3.45 | 3.05 | 3.21 | 2.92 |
| 2017 | -0.04 | -0.16 | -0.46 | 0.01 | -0.41 | -0.16 | -0.46 |
| 2018 | 0.03 | 0.09 | -0.22 | 0.16 | -0.27 | 0.09 | -0.22 |
| 2019 | 0.11 | 0.94 | 0.61 | 1.13 | 0.68 | 0.94 | 0.61 |
| 2020 | -0.77 | -1.49 | -1.71 | -1.87 | -2.16 | -1.49 | -1.71 |
| 2021 | 0.72 | 1.64 | 1.42 | 1.56 | 1.25 | 1.64 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.84

- Top 1% of name-days: 8% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.78% against 1.84%).
- Against the market: long side 1.20% a year (Sharpe 0.53), short side 0.64% (Sharpe 0.34; positive = its names lagged the market); long share 65%. Raw: long 9.07%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 153% | 2.81% | 1.07 | 0.65 |
| mid | -54% | -0.99% | -0.48 | 0.34 |
| high | 1% | 0.02% | 0.17 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.094% | 5.1% | 1910 |
| MGNX@2013-10-10 | MGNX | 0.070% | 3.8% | 1741 |
| ICPT@2012-10-11 | ICPT | 0.057% | 3.1% | 2013 |
| ENSG@2007-11-09 | ENSG | 0.049% | 2.7% | 2512 |
| LE@2014-04-07 | LE | 0.049% | 2.7% | 1700 |
| ITCI@2014-01-31 | ITCI | -0.047% | -2.6% | 1594 |
| RUN@2015-08-05 | RUN | -0.047% | -2.5% | 1299 |
| EBIX@2004-01-02 | EBIX | -0.047% | -2.5% | 2490 |
| CDIS@2004-01-02 | HLX | -0.045% | -2.5% | 1933 |
| VPRT@2005-09-30 | CMPR | -0.045% | -2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00174 | 281.1% | 0.4880% | 2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00173 | 230.9% | 0.3994% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00195 | 171.6% | -0.3338% | -1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00228 | 130.4% | 0.2975% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00254 | 112.4% | -0.2859% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00238 | 119.6% | 0.2845% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2576% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00189 | 121.7% | 0.2300% | 1.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00265 | -82.8% | -0.2194% | -1.2% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00129 | 168.1% | -0.2173% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 8% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.73% against 1.75%).
- Against the market: long side 1.21% a year (Sharpe 0.51), short side 0.53% (Sharpe 0.28; positive = its names lagged the market); long share 69%. Raw: long 9.08%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 159% | 2.78% | 1.03 | 0.66 |
| mid | -60% | -1.04% | -0.50 | 0.34 |
| high | 1% | 0.01% | 0.56 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.091% | 5.2% | 1658 |
| PRTA@2012-12-21 | PRTA | 0.085% | 4.8% | 1907 |
| LE@2014-04-07 | LE | 0.051% | 2.9% | 1700 |
| RUN@2015-08-05 | RUN | -0.051% | -2.9% | 795 |
| GHQ@2008-03-20 | IRDM | -0.048% | -2.7% | 2442 |
| ICPT@2012-10-11 | ICPT | 0.048% | 2.7% | 302 |
| ENSG@2007-11-09 | ENSG | 0.047% | 2.7% | 2512 |
| ALLK@2018-07-19 | ALLK | -0.045% | -2.6% | 485 |
| CDIS@2004-01-02 | HLX | -0.045% | -2.5% | 1660 |
| USNA@2004-01-02 | USNA | -0.043% | -2.5% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00181 | 281.1% | 0.5098% | 2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00215 | 230.9% | 0.4968% | 2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00257 | 146.0% | 0.3753% | 2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00190 | 193.5% | -0.3671% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00195 | 171.6% | -0.3345% | -1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00236 | 130.4% | 0.3076% | 1.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00236 | 119.6% | 0.2818% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00227 | 112.4% | -0.2550% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00195 | 121.7% | 0.2372% | 1.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00247 | -82.8% | -0.2044% | -1.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.30 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **72,732**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
