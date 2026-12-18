# r2_in5_buy_breadth__seas_hist_small

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; -SEAS(NB) where NB = 0, else 0; W = 30 sessions, traded in the less liquid half only.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.95 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.08 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 15% / -16% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.47 |
| IC t-stat (Newey-West, 10 lags) | -1.56 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0030 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.66 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.85 | 0.66 |
| residual Sharpe after momentum and reversal | 0.95 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.62 |
| rank IC x 100 | -0.21 | -0.20 |
| IC t-stat | -1.56 | -1.53 |
| P&L t-stat, gross, unsmoothed | 2.50 | 1.90 |
| Sharpe, gross, best-net half-life | 0.94 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.94 | **0.95** | -0.03 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.85 | 0.80 | -0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.03 | 0.06 | 0.03 | 0.03 | -0.07 | -0.08 | -0.04 | 0.09 | -0.08 | -0.03 | -0.08 | -0.07 | -0.19 | -0.01 | 0.10 | 0.78 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.85 | -0.17% | 1.48% | 11.8% |
| 2 | 0.14 | 0.86 | 0.25% | 1.04% | 8.3% |
| 5 | 0.20 | 0.82 | 0.35% | 0.84% | 6.7% |
| 10 | 0.25 | 0.80 | 0.43% | 0.68% | 5.4% |
| 20 | 0.34 | 0.82 | 0.56% | 0.54% | 4.3% |
| 40 | 0.47 | 0.89 | 0.77% | 0.44% | 3.5% |
| 60 | 0.55 | 0.94 | 0.90% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.19 | -0.19 | -0.20 | -0.18 | -0.19 | -0.20 | -0.18 | -0.17 | -0.16 | -0.17 | -0.20 | -0.18 | -0.20 | -0.19 | -0.18 | -0.20 | -0.20 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.36 | -0.26 | -0.74 | -0.31 | -1.60 | -0.26 | -0.74 |
| 2013 | 0.01 | -1.12 | -1.59 | 0.82 | -0.20 | -1.12 | -1.59 |
| 2014 | -0.76 | 0.46 | -0.00 | -0.11 | -1.27 | 0.46 | -0.00 |
| 2015 | -0.08 | 1.53 | 1.13 | -0.05 | -1.02 | 1.53 | 1.13 |
| 2016 | 0.47 | 1.64 | 1.24 | 3.01 | 2.08 | 1.64 | 1.24 |
| 2017 | -0.66 | -1.00 | -1.43 | -0.27 | -1.18 | -1.00 | -1.43 |
| 2018 | 0.02 | 2.98 | 2.57 | 1.33 | 0.43 | 2.98 | 2.57 |
| 2019 | -0.33 | 1.20 | 0.84 | 1.06 | 0.08 | 1.20 | 0.84 |
| 2020 | -0.28 | 2.16 | 1.85 | 1.99 | 1.27 | 2.16 | 1.85 |
| 2021 | -0.11 | 0.41 | 0.03 | 0.06 | -0.86 | 0.41 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.94

- Top 1% of name-days: -26% of the gross P&L (15% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 1.68% against 1.54%).
- Against the market: long side 0.80% a year (Sharpe 0.42), short side 0.73% (Sharpe 0.35; positive = its names lagged the market); long share 52%. Raw: long 8.67%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.34% | 0.96 | 0.66 |
| mid | 12% | 0.19% | 0.21 | 0.33 |
| high | 1% | 0.01% | 0.13 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARQL@2004-01-02 |  | -0.071% | -4.6% | 168 |
| FLGT@2016-09-29 | FLGT | -0.070% | -4.6% | 441 |
| KRYS@2017-09-20 | KRYS | -0.056% | -3.6% | 587 |
| FRGIV@2012-04-26 | FRGI | 0.053% | 3.4% | 1699 |
| JOE@2004-01-02 | JOE | -0.052% | -3.4% | 2517 |
| NNBR@2004-02-06 | NNBR | 0.052% | 3.4% | 1152 |
| AVAN@2008-04-07 | CLDX | -0.050% | -3.2% | 920 |
| GHQ@2008-03-20 | IRDM | -0.049% | -3.2% | 2517 |
| GTT@2013-06-17 | GTT | 0.049% | 3.2% | 818 |
| TREE@2008-08-21 | TREE | -0.048% | -3.1% | 1741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00379 | 103.9% | -0.3939% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00228 | 171.6% | -0.3920% | -2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00120 | 281.1% | 0.3368% | 2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00171 | 193.5% | -0.3308% | -2.1% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00526 | 61.5% | -0.3232% | -2.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00364 | -87.3% | 0.3175% | 2.1% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00186 | 168.1% | -0.3133% | -2.0% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00507 | 60.2% | -0.3050% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2883% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00212 | 121.7% | -0.2578% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: -82% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.40% against 1.56%).
- Against the market: long side 0.72% a year (Sharpe 0.32), short side 0.83% (Sharpe 0.31; positive = its names lagged the market); long share 46%. Raw: long 8.59%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.46% | 0.93 | 0.68 |
| mid | 6% | 0.10% | 0.09 | 0.32 |
| high | 0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.134% | 8.6% | 1301 |
| EPZM@2013-05-31 | EPZM | -0.104% | -6.6% | 1783 |
| INSM@2004-01-02 | INSM | -0.094% | -6.0% | 1992 |
| ITCI@2014-01-31 | ITCI | -0.091% | -5.8% | 1395 |
| CWEI@2004-01-02 | CWEI | 0.080% | 5.1% | 1187 |
| WATT@2014-03-28 | WATT | -0.078% | -5.0% | 595 |
| VRTV@2014-07-02 | VRTV | 0.077% | 4.9% | 941 |
| LE@2014-04-07 | LE | 0.074% | 4.8% | 1700 |
| ASPS@2009-08-10 | ASPS | 0.074% | 4.7% | 1886 |
| BZH@2004-01-02 | BZH | 0.070% | 4.5% | 2135 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00366 | 168.1% | -0.6145% | -3.9% |  |
| 2017-05-02 | ANGI@2011-11-17 | ANGI | -0.00700 | 61.5% | -0.4302% | -2.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00486 | -87.3% | 0.4242% | 2.7% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00211 | 193.5% | -0.4078% | -2.6% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00709 | -55.6% | 0.3941% | 2.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00483 | -81.2% | 0.3918% | 2.5% | yes |
| 2016-11-02 | CEMP@2012-02-03 | CEMP | -0.00602 | -60.9% | 0.3665% | 2.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00285 | 121.7% | -0.3471% | -2.2% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00701 | -48.9% | 0.3429% | 2.2% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | -0.00457 | 69.6% | -0.3184% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.01 | 2.19 |

## Trials

Trials in this window, every evaluation counted: **32,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
